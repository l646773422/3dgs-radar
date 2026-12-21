from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from radar.config import HttpClient, RadarConfig, load_config
from radar.guard import (
    commit_and_push_apply,
    get_staged_files,
    get_tracked_and_untracked_files,
    run_git,
    scan_paths,
    scan_text,
)
from radar.hydrate import hydrate_run
from radar.registry import CursorStore, Registry, compute_next_check_at
from radar.render import (
    render_daily_digest,
    render_indexes,
    render_item_card,
    render_weekly_rollup,
    update_readme_latest,
)
from radar.schema import validate_decisions
from radar.sources import (
    classify_github_repo_code_status,
    collect_arxiv,
    collect_github_radar,
    collect_github_repos,
    collect_hn,
    collect_huggingface_daily,
    collect_npm,
    collect_rss_feeds,
    poll_milestones,
)
from radar.utils import (
    LockError,
    atomic_write_json,
    atomic_write_text,
    business_date,
    canonicalize_url,
    extract_arxiv_id,
    extract_github_repo,
    iso_utc,
    iso_week_label,
    parse_iso_utc,
    run_lock,
    sha256_text,
    utc_now,
    write_if_changed,
)


def _freeze_candidates(run_dir: Path, payload: dict[str, Any]) -> dict[str, Any]:
    """Compute canonical sha256 over the candidates list and persist atomically."""
    canonical_body = json.dumps(payload["candidates"], ensure_ascii=False, sort_keys=True)
    payload["candidates_sha256"] = sha256_text(canonical_body)
    atomic_write_json(run_dir / "candidates.json", payload)
    return payload


def _extract_new_github_repo_urls(
    raw_urls: list[str],
    existing_code_url: str | None,
) -> list[tuple[str, str]]:
    """Return deduplicated (owner/repo, https://github.com/owner/repo) pairs not already recorded as existing_code_url."""
    existing_slug = extract_github_repo(existing_code_url or "")
    existing_slug_low = existing_slug.lower() if existing_slug else None
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for raw_url in raw_urls:
        slug = extract_github_repo(str(raw_url or ""))
        if not slug:
            continue
        low = slug.lower()
        if low == existing_slug_low or low in seen:
            continue
        seen.add(low)
        out.append((slug, f"https://github.com/{slug}"))
    return out


def _dedup_and_annotate(
    raw_items: list[dict[str, Any]],
    registry: Registry,
    *,
    client: HttpClient | None = None,
    cfg: RadarConfig | None = None,
    now: datetime | None = None,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Separate incoming raw items into:
    - candidates: truly new items or substantive milestones requiring Bot decision
    - silent_merges: already-known items from another source (merged silently into registry on apply)
    - collisions: hard alias conflicts requiring operator attention
    """
    ref_now = now or utc_now()
    candidates: list[dict[str, Any]] = []
    silent_merges: list[dict[str, Any]] = []
    collisions: list[dict[str, Any]] = []
    batch_alias_map: dict[str, int] = {}
    seen_event_ids: set[str] = set()
    inspected_repos: dict[str, dict[str, Any] | None] = {}

    for raw in raw_items:
        kind = raw.get("kind", "paper")
        if kind == "milestone":
            ev_id = raw.get("event_id")
            if ev_id and (ev_id in registry.event_ids or ev_id in seen_event_ids):
                continue
            if ev_id:
                seen_event_ids.add(ev_id)
            cand = dict(raw)
            cand["candidate_id"] = f"c-{len(candidates) + 1:04d}"
            candidates.append(cand)
            continue

        aliases = list(dict.fromkeys([a for a in raw.get("aliases", []) if a]))
        if not aliases and raw.get("url"):
            aliases = [f"url:{canonicalize_url(raw['url'])}"]
        raw["aliases"] = aliases

        matched_id, all_matched = registry.find_by_aliases(aliases)
        if len(all_matched) > 1:
            collisions.append({"title": raw.get("title"), "aliases": aliases, "matched_ids": all_matched})
            continue
        if matched_id is not None:
            existing = registry.items[matched_id]
            # Check if arXiv RSS replace bumped version (milestone candidate)
            if (
                raw.get("announce_type") in {"replace", "replace-cross"}
                and raw.get("arxiv_version")
                and int(raw["arxiv_version"]) > int(existing.get("arxiv_version") or 1)
            ):
                ev_id = f"milestone:{matched_id}:arxiv_v{raw['arxiv_version']}"
                if ev_id not in registry.event_ids and ev_id not in seen_event_ids:
                    seen_event_ids.add(ev_id)
                    cand = dict(raw)
                    cand["kind"] = "milestone"
                    cand["milestone_type"] = "arxiv_revision"
                    cand["milestone_target_id"] = matched_id
                    cand["event_id"] = ev_id
                    cand["candidate_id"] = f"c-{len(candidates) + 1:04d}"
                    candidates.append(cand)
                    continue

            is_tracked_paper_needing_code = (
                existing.get("kind") == "paper"
                and existing.get("status") in {"must-read", "watchlist"}
                and existing.get("code_status") != "released"
            )
            new_gh_repos = (
                _extract_new_github_repo_urls(raw.get("detected_github_urls") or [], existing.get("code_url"))
                if is_tracked_paper_needing_code
                else []
            )
            inspected_placeholder: dict[str, Any] | None = None
            if new_gh_repos and client is not None and cfg is not None:
                emitted_code_release = False
                for repo_slug, _repo_url in new_gh_repos:
                    cache_key = repo_slug.lower()
                    if cache_key in inspected_repos:
                        repo_info = inspected_repos[cache_key]
                        if repo_info is None:
                            continue
                    else:
                        try:
                            repo_info = classify_github_repo_code_status(client, cfg, repo_slug)
                            inspected_repos[cache_key] = repo_info
                        except Exception:
                            inspected_repos[cache_key] = None
                            continue
                    if repo_info["code_status"] == "released":
                        ev_id = f"milestone:{matched_id}:code_released:{repo_info['repo_id']}"
                        if ev_id not in registry.event_ids and ev_id not in seen_event_ids:
                            seen_event_ids.add(ev_id)
                            cand_aliases = [a for a in aliases if a not in existing.get("aliases", [])]
                            repo_alias = f"github_repo_id:{repo_info['repo_id']}"
                            if (
                                registry.alias_to_id.get(repo_alias) in (None, matched_id)
                                and repo_alias not in existing.get("aliases", [])
                            ):
                                cand_aliases.insert(0, repo_alias)
                            candidates.append(
                                {
                                    "candidate_id": f"c-{len(candidates) + 1:04d}",
                                    "kind": "milestone",
                                    "milestone_type": "code_released",
                                    "milestone_target_id": matched_id,
                                    "event_id": ev_id,
                                    "title": f"[Code Released] {existing.get('title') or raw.get('title', '')}",
                                    "url": repo_info["url"],
                                    "aliases": list(dict.fromkeys(cand_aliases)),
                                    "source": raw.get("source") or "silent_merge",
                                    "published_utc": raw.get("published_utc") or iso_utc(ref_now),
                                    "code_status": "released",
                                    "code_url": repo_info["url"],
                                    "license": repo_info["license"],
                                    "snippet": (
                                        f"Tracked paper {matched_id} now has substantive code discovered via "
                                        f"{raw.get('source') or 'cross-source merge'} at {repo_info['url']} "
                                        f"({repo_info['code_files']} code files, "
                                        f"license={repo_info['license'] or 'unknown'}, stars={repo_info['stars']})."
                                    ),
                                }
                            )
                        emitted_code_release = True
                        break
                    elif inspected_placeholder is None:
                        inspected_placeholder = repo_info
                if emitted_code_release:
                    continue

            sm_entry: dict[str, Any] = {
                "item_id": matched_id,
                "source": raw.get("source"),
                "url": raw.get("url"),
                "add_aliases": [a for a in aliases if a not in existing.get("aliases", [])],
                "upvotes": raw.get("upvotes"),
                "points": raw.get("points"),
                "detected_github_urls": raw.get("detected_github_urls", []),
            }
            if new_gh_repos:
                if inspected_placeholder is not None:
                    sm_entry["discovered_code_url"] = inspected_placeholder["url"]
                    sm_entry["discovered_code_status"] = inspected_placeholder["code_status"]
                    sm_entry["discovered_code_checked_at"] = iso_utc(ref_now)
                    sm_entry["schedule_immediate_code_check"] = False
                else:
                    sm_entry["discovered_code_url"] = new_gh_repos[0][1]
                    sm_entry["schedule_immediate_code_check"] = True
            silent_merges.append(sm_entry)
            continue

        # Intra-batch dedup across multiple sources in the same run (e.g., arXiv + HF + HN)
        existing_batch_idx: int | None = None
        for al in aliases:
            if al in batch_alias_map:
                existing_batch_idx = batch_alias_map[al]
                break
        if existing_batch_idx is not None:
            prev = candidates[existing_batch_idx]
            prev["aliases"] = list(dict.fromkeys([*prev.get("aliases", []), *aliases]))
            prev.setdefault("extra_sources", []).append(
                {"source": raw.get("source"), "url": raw.get("url"), "upvotes": raw.get("upvotes"), "points": raw.get("points")}
            )
            if raw.get("detected_github_urls"):
                prev["detected_github_urls"] = list(
                    dict.fromkeys([*prev.get("detected_github_urls", []), *raw["detected_github_urls"]])
                )
            for al in prev["aliases"]:
                batch_alias_map[al] = existing_batch_idx
            continue

        cand = dict(raw)
        cand["candidate_id"] = f"c-{len(candidates) + 1:04d}"
        cand["possible_duplicate_of"] = registry.find_title_matches(cand.get("title", ""))
        idx = len(candidates)
        candidates.append(cand)
        for al in aliases:
            batch_alias_map[al] = idx

    return candidates, silent_merges, collisions


def cmd_precheck(cfg: RadarConfig, args: argparse.Namespace) -> int:
    """Fast precheck: repo health, UTF-8, git remote, lock, registry integrity, optional proxy info."""
    problems: list[str] = []
    if not (cfg.repo_root / ".git").exists():
        problems.append("Not a Git repository")
    try:
        reg = Registry.load(cfg.repo_root / "state" / "registry.jsonl")
    except Exception as exc:
        problems.append(f"Registry integrity error: {exc}")
        reg = None

    lock_path = cfg.repo_root / "state" / "run.lock"
    if lock_path.exists():
        problems.append(f"Active lock file present: {lock_path.name}")

    remote = run_git(cfg.repo_root, ["remote", "get-url", "origin"], check=False)
    out = {
        "ok": len(problems) == 0,
        "repo_root_name": cfg.repo_root.name,
        "business_date": business_date(tz_name=cfg.timezone),
        "registry_items": len(reg.items) if reg else 0,
        "registry_warnings": reg.warnings if reg else [],
        "github_token_configured": bool(cfg.github_token),
        "proxy_configured": bool(cfg.proxies),
        "origin_configured": remote.returncode == 0 and bool(remote.stdout.strip()),
        "problems": problems,
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0 if out["ok"] else 1


def cmd_fetch(cfg: RadarConfig, args: argparse.Namespace) -> int:
    now = utc_now()
    biz_date = args.date or business_date(now, cfg.timezone)
    run_id = args.run or f"{biz_date}-{now.strftime('%H%M%S')}"
    run_dir = cfg.repo_root / "runs" / run_id
    lock_path = cfg.repo_root / "state" / "run.lock"

    with run_lock(lock_path):
        registry = Registry.load(cfg.repo_root / "state" / "registry.jsonl")
        cursors = CursorStore.load(cfg.repo_root / "state" / "cursors.json")
        client = HttpClient(cfg)

        raw_items: list[dict[str, Any]] = []
        source_health: dict[str, Any] = {}
        pending_watermarks: dict[str, dict[str, Any]] = {}
        backfill = args.backfill_days

        if not args.offline_fixture:
            # 1. arXiv
            arx_items, arx_info = collect_arxiv(client, cfg, cursors, now=now, force_backfill_days=backfill)
            raw_items.extend(arx_items)
            source_health["arxiv"] = arx_info
            if arx_info.get("status") == "ok" and arx_info.get("watermark_utc"):
                pending_watermarks["arxiv"] = {"watermark_utc": arx_info["watermark_utc"]}

            # 2. HuggingFace Daily Papers
            hf_items, hf_info = collect_huggingface_daily(client, cfg, cursors, now=now)
            raw_items.extend(hf_items)
            source_health["huggingface_daily"] = hf_info
            if hf_info.get("status") == "ok" and hf_info.get("watermark_utc"):
                pending_watermarks["huggingface_daily"] = {"watermark_utc": hf_info["watermark_utc"]}

            # 3. GitHub tiered repos
            gh_items, gh_info = collect_github_repos(client, cfg, cursors, now=now, force_backfill_days=backfill)
            raw_items.extend(gh_items)
            for rkey, rinfo in gh_info.get("per_repo", {}).items():
                source_health[rkey] = rinfo
                if rinfo.get("status") == "ok" and rinfo.get("watermark_utc"):
                    pending_watermarks[rkey] = {
                        "watermark_utc": rinfo["watermark_utc"],
                        "extra": rinfo.get("extra"),
                    }

            # 4. GitHub emerging radar
            rad_items, rad_info = collect_github_radar(client, cfg, cursors, now=now)
            raw_items.extend(rad_items)
            source_health["github_radar"] = rad_info
            if rad_info.get("status") == "ok" and rad_info.get("watermark_utc"):
                pending_watermarks["github_radar"] = {"watermark_utc": rad_info["watermark_utc"]}

            # 5. npm registry
            npm_items, npm_info = collect_npm(client, cfg, cursors, now=now, force_backfill_days=backfill)
            raw_items.extend(npm_items)
            if npm_info.get("per_package"):
                for pkey, pinfo in npm_info["per_package"].items():
                    source_health[pkey] = pinfo
                    if pinfo.get("status") == "ok" and pinfo.get("watermark_utc"):
                        pending_watermarks[pkey] = {"watermark_utc": pinfo["watermark_utc"]}
                if npm_info.get("status") == "ok" and npm_info.get("watermark_utc"):
                    pending_watermarks["npm"] = {"watermark_utc": npm_info["watermark_utc"]}
            else:
                source_health["npm"] = npm_info
                if npm_info.get("status") == "ok" and npm_info.get("watermark_utc"):
                    pending_watermarks["npm"] = {"watermark_utc": npm_info["watermark_utc"]}

            # 6. HN Algolia
            hn_items, hn_info = collect_hn(client, cfg, cursors, now=now, force_backfill_days=backfill)
            raw_items.extend(hn_items)
            source_health["hn_algolia"] = hn_info
            if hn_info.get("status") == "ok" and hn_info.get("watermark_utc"):
                pending_watermarks["hn_algolia"] = {"watermark_utc": hn_info["watermark_utc"]}

            # 7. RSS / Atom feeds
            rss_items, rss_info = collect_rss_feeds(client, cfg, cursors, now=now, force_backfill_days=backfill)
            raw_items.extend(rss_items)
            for fkey, finfo in rss_info.get("per_feed", {}).items():
                source_health[fkey] = finfo
                if finfo.get("status") == "ok" and finfo.get("watermark_utc"):
                    pending_watermarks[fkey] = {"watermark_utc": finfo["watermark_utc"]}

            # 8. Active delayed milestone poller
            ms_events, ms_info = poll_milestones(client, cfg, registry, now=now)
            raw_items.extend(ms_events)
            source_health["milestone_poller"] = {
                "status": ms_info.get("status"),
                "count": ms_info.get("events", 0),
                "checked": ms_info.get("checked", 0),
                "error": "; ".join(ms_info.get("errors", [])) or None,
            }
            milestone_checked_updates = ms_info.get("checked_updates", [])
        else:
            fixture_data = json.loads(Path(args.offline_fixture).read_text(encoding="utf-8"))
            raw_items = fixture_data.get("items", [])
            source_health = fixture_data.get("source_health", {"fixture": {"status": "ok", "count": len(raw_items)}})
            pending_watermarks = fixture_data.get("pending_watermarks", {})
            milestone_checked_updates = fixture_data.get("milestone_checked_updates", [])

        candidates, silent_merges, collisions = _dedup_and_annotate(
            raw_items,
            registry,
            client=None if args.offline_fixture else client,
            cfg=cfg,
            now=now,
        )
        run_dir.mkdir(parents=True, exist_ok=True)
        payload = {
            "schema_version": 1,
            "run_id": run_id,
            "business_date": biz_date,
            "fetched_at_utc": iso_utc(now),
            "candidates": candidates,
            "silent_merges": silent_merges,
            "collisions": collisions,
            "source_health": source_health,
            "pending_watermarks": pending_watermarks,
            "milestone_checked_updates": milestone_checked_updates,
        }
        payload = _freeze_candidates(run_dir, payload)
        atomic_write_json(
            run_dir / "state.json",
            {
                "run_id": run_id,
                "business_date": biz_date,
                "stage": "fetched",
                "candidates_sha256": payload["candidates_sha256"],
                "updated_at_utc": iso_utc(now),
            },
        )
        print(
            json.dumps(
                {
                    "run_id": run_id,
                    "business_date": biz_date,
                    "candidates_count": len(candidates),
                    "silent_merges_count": len(silent_merges),
                    "collisions_count": len(collisions),
                    "candidates_sha256": payload["candidates_sha256"],
                    "degraded_sources": [
                        k for k, v in source_health.items() if isinstance(v, dict) and v.get("status") == "degraded"
                    ],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0


def cmd_ingest(cfg: RadarConfig, args: argparse.Namespace) -> int:
    """Ingest ad-hoc Bot web discoveries through the exact same normalization & dedup gate."""
    run_dir = cfg.repo_root / "runs" / args.run
    cand_path = run_dir / "candidates.json"
    if not cand_path.exists():
        print(f"Run not found: {args.run}", file=sys.stderr)
        return 1

    with run_lock(cfg.repo_root / "state" / "run.lock"):
        registry = Registry.load(cfg.repo_root / "state" / "registry.jsonl")
        cand_doc = json.loads(cand_path.read_text(encoding="utf-8"))
        extras = json.loads(Path(args.file).read_text(encoding="utf-8"))
        if not isinstance(extras, list):
            print("extra_items file must be a JSON array", file=sys.stderr)
            return 1

        existing_aliases: set[str] = set()
        for c in cand_doc.get("candidates", []):
            existing_aliases.update(c.get("aliases", []))

        added = 0
        skipped_dup = 0
        for item in extras:
            url = str(item.get("url") or "").strip()
            title = str(item.get("title") or "").strip()
            if not url or not title:
                continue
            aliases = []
            arx = extract_arxiv_id(url)
            if arx:
                aliases.append(f"arxiv:{arx[0]}")
            else:
                aliases.append(f"url:{canonicalize_url(url)}")
            matched_id, _ = registry.find_by_aliases(aliases)
            if matched_id or any(a in existing_aliases for a in aliases):
                skipped_dup += 1
                continue
            new_cid = f"c-{len(cand_doc['candidates']) + 1:04d}"
            cand = {
                "candidate_id": new_cid,
                "kind": item.get("kind", "post"),
                "title": title,
                "url": canonicalize_url(url),
                "aliases": aliases,
                "source": item.get("source", "bot_search"),
                "published_utc": item.get("published_utc") or iso_utc(),
                "snippet": str(item.get("snippet") or "")[:1600],
                "possible_duplicate_of": registry.find_title_matches(title),
            }
            cand_doc["candidates"].append(cand)
            existing_aliases.update(aliases)
            added += 1

        cand_doc = _freeze_candidates(run_dir, cand_doc)
        print(
            json.dumps(
                {
                    "run_id": args.run,
                    "added": added,
                    "skipped_duplicates": skipped_dup,
                    "candidates_sha256": cand_doc["candidates_sha256"],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0


def cmd_hydrate(cfg: RadarConfig, args: argparse.Namespace) -> int:
    run_dir = cfg.repo_root / "runs" / args.run
    if not (run_dir / "candidates.json").exists():
        print(f"Run not found: {args.run}", file=sys.stderr)
        return 1
    cids = [x.strip() for x in args.ids.split(",") if x.strip()]
    client = HttpClient(cfg)
    manifest = hydrate_run(run_dir, cids, client, cfg)
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


def cmd_apply(cfg: RadarConfig, args: argparse.Namespace) -> int:
    run_dir = cfg.repo_root / "runs" / args.run
    cand_path = run_dir / "candidates.json"
    dec_path = run_dir / "decisions.json"
    state_path = run_dir / "state.json"

    if not cand_path.exists() or not dec_path.exists():
        print(f"Missing candidates.json or decisions.json in runs/{args.run}", file=sys.stderr)
        return 1

    with run_lock(cfg.repo_root / "state" / "run.lock"):
        state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {}
        if state.get("stage") == "pushed" and not args.force:
            print(json.dumps({"run_id": args.run, "status": "already_pushed", "sha": state.get("committed_sha")}, indent=2))
            return 0
        if state.get("stage") == "applied" and not args.force:
            if args.push:
                # Crash-after-commit recovery: only finish idempotent push without re-mutating registry!
                git_res = commit_and_push_apply(
                    cfg.repo_root, [], f"radar: retry push for {args.run}", cfg, push=True
                )
                if git_res["pushed"]:
                    state["stage"] = "pushed"
                    state["updated_at_utc"] = iso_utc()
                    atomic_write_json(state_path, state)
                print(json.dumps({"run_id": args.run, "status": "recovered_push", **git_res}, ensure_ascii=False, indent=2))
                return 0
            print(json.dumps({"run_id": args.run, "status": "already_applied", "sha": state.get("committed_sha")}, indent=2))
            return 0

        cand_doc = json.loads(cand_path.read_text(encoding="utf-8"))
        dec_raw_text = dec_path.read_text(encoding="utf-8")
        pre_guard_violations = scan_text(dec_raw_text, f"runs/{args.run}/decisions.json", cfg)
        if pre_guard_violations:
            print("Guardrail blocked decisions.json before state mutation:\n" + "\n".join(pre_guard_violations), file=sys.stderr)
            return 3
        dec_doc = json.loads(dec_raw_text)
        registry = Registry.load(cfg.repo_root / "state" / "registry.jsonl")
        cursors = CursorStore.load(cfg.repo_root / "state" / "cursors.json")

        h_path = run_dir / "deep_context" / "manifest.json"
        hydrated_manifest = json.loads(h_path.read_text(encoding="utf-8")) if h_path.exists() else None

        if cand_doc.get("collisions"):
            print(
                f"Blocked apply: {len(cand_doc['collisions'])} hard alias collisions need manual resolution.",
                file=sys.stderr,
            )
            return 2

        val_errors = validate_decisions(dec_doc, cand_doc, cfg, registry, hydrated_manifest=hydrated_manifest)
        if val_errors:
            print("decisions.json validation failed:\n- " + "\n- ".join(val_errors), file=sys.stderr)
            return 2

        biz_date = cand_doc["business_date"]
        now = utc_now()
        now_iso = iso_utc(now)
        intervals = [int(d) for d in cfg.sources.get("milestones", {}).get("check_intervals_days", [3, 7, 14, 30, 60, 90])]

        # Track gap since last successful apply
        prev_date_str = cursors.get_meta("last_apply_business_date")
        last_run_gap_days: int | None = None
        if prev_date_str:
            try:
                d_prev = datetime.strptime(prev_date_str, "%Y-%m-%d")
                d_curr = datetime.strptime(biz_date, "%Y-%m-%d")
                last_run_gap_days = (d_curr - d_prev).days
            except ValueError:
                pass

        changed_files: list[str] = []
        must_reads: list[dict[str, Any]] = []
        watchlist: list[dict[str, Any]] = []
        ecosystem: list[dict[str, Any]] = []
        skipped: list[dict[str, Any]] = []
        milestones_out: list[tuple[dict[str, Any], dict[str, Any]]] = []
        touched_item_ids: set[str] = set()

        # 1. Apply silent cross-source merges
        for sm in cand_doc.get("silent_merges", []):
            iid = sm["item_id"]
            if iid not in registry.items:
                continue
            existing = registry.items[iid]
            set_fields: dict[str, Any] = {"last_seen": now_iso}
            if (
                existing.get("kind") == "paper"
                and existing.get("status") in {"must-read", "watchlist"}
                and existing.get("code_status") != "released"
            ):
                disc_url = sm.get("discovered_code_url")
                if not disc_url and sm.get("detected_github_urls"):
                    new_repos = _extract_new_github_repo_urls(
                        sm.get("detected_github_urls") or [], existing.get("code_url")
                    )
                    if new_repos:
                        disc_url = new_repos[0][1]
                if disc_url:
                    existing_slug = extract_github_repo(existing.get("code_url") or "")
                    disc_slug = extract_github_repo(str(disc_url))
                    if not existing_slug or (disc_slug and disc_slug.lower() != existing_slug.lower()):
                        set_fields["code_url"] = disc_url
                        disc_status = sm.get("discovered_code_status")
                        if disc_status == "placeholder" and existing.get("code_status") in (None, "none"):
                            set_fields["code_status"] = "placeholder"
                        if sm.get("discovered_code_checked_at"):
                            set_fields["code_checked_at"] = sm["discovered_code_checked_at"]
                            if not existing.get("next_code_check_at"):
                                set_fields["next_code_check_at"] = (
                                    compute_next_check_at(
                                        existing.get("first_seen") or now_iso, intervals, now=now
                                    )
                                    or iso_utc(now + timedelta(days=intervals[0] if intervals else 3))
                                )
                        else:
                            set_fields["next_code_check_at"] = now_iso
            registry.update_item(
                iid,
                run_id=args.run,
                add_aliases=sm.get("add_aliases") or None,
                add_sources=[{"source": sm.get("source"), "url": sm.get("url"), "seen_at": now_iso}],
                set_fields=set_fields,
            )
            touched_item_ids.add(iid)

        # 2. Apply milestone poll check timestamps (no milestone event yet)
        for upd_chk in cand_doc.get("milestone_checked_updates", []):
            iid = upd_chk["item_id"]
            if iid not in registry.items:
                continue
            fields = {k: v for k, v in upd_chk.items() if k != "item_id"}
            registry.update_item(iid, run_id=args.run, set_fields=fields)

        # 3. Apply Bot decisions
        cand_map = {c["candidate_id"]: c for c in cand_doc.get("candidates", [])}
        for dec in dec_doc["decisions"]:
            cand = cand_map[dec["candidate_id"]]
            action = dec["action"]
            if action == "create":
                item_id = registry.next_item_id(biz_date)
                card_path = registry.make_card_path(item_id, biz_date, cand["title"])
                code_status = dec.get("code_status")
                if not code_status:
                    code_status = "not_applicable" if cand.get("kind") != "paper" else ("placeholder" if cand.get("detected_github_urls") else "none")
                code_url = dec.get("code_url") or (
                    cand["detected_github_urls"][0] if cand.get("detected_github_urls") else None
                )
                next_check = (
                    compute_next_check_at(now_iso, intervals, now=now)
                    if cand.get("kind") == "paper"
                    and dec["status"] in {"must-read", "watchlist"}
                    and code_status != "released"
                    else None
                )
                sources_list = [{"source": cand.get("source"), "url": cand.get("url"), "seen_at": now_iso}]
                for es in cand.get("extra_sources", []):
                    sources_list.append({"source": es.get("source"), "url": es.get("url"), "seen_at": now_iso})

                new_item: dict[str, Any] = {
                    "schema_version": 1,
                    "id": item_id,
                    "card_path": card_path,
                    "title": cand["title"],
                    "kind": cand.get("kind", "paper"),
                    "url": cand.get("url", ""),
                    "aliases": list(cand.get("aliases", [])),
                    "status": dec["status"],
                    "status_reason": dec["status_reason"],
                    "read_depth": dec["read_depth"],
                    "relevance_score": float(dec["relevance_score"]),
                    "tags": list(dec.get("tags", [])),
                    "target_projects": list(dec.get("target_projects", [])),
                    "one_liner": "" if dec["status"] == "skipped" else str(dec.get("one_liner") or "").strip(),
                    "summary": "" if dec["status"] == "skipped" else str(dec.get("summary") or "").strip(),
                    "project_notes": {} if dec["status"] == "skipped" else dict(dec.get("project_notes") or {}),
                    "evidence": [] if dec["status"] == "skipped" else list(dec.get("evidence") or []),
                    "related_ids": list(dec.get("related_ids") or []),
                    "matched_keywords": list(cand.get("matched_keywords") or []),
                    "code_status": code_status,
                    "code_url": code_url,
                    "code_checked_at": now_iso if cand.get("kind") == "paper" else None,
                    "next_code_check_at": next_check,
                    "license": dec.get("license") or cand.get("license"),
                    "venue": dec.get("venue") or cand.get("journal_ref"),
                    "arxiv_id": cand.get("arxiv_id"),
                    "arxiv_version": cand.get("arxiv_version"),
                    "sources": sources_list,
                    "updates": [],
                    "first_seen": now_iso,
                    "first_seen_date": biz_date,
                    "last_seen": now_iso,
                    "generated_by": dec_doc["generated_by"],
                    "human_reviewed": False,
                }
                created = registry.create_item(new_item, run_id=args.run)
                touched_item_ids.add(item_id)
                if created["status"] == "skipped":
                    skipped.append(created)
                elif created["kind"] in {"release", "pr"} and created["status"] != "must-read":
                    ecosystem.append(created)
                elif created["status"] == "must-read":
                    must_reads.append(created)
                else:
                    watchlist.append(created)

            elif action == "merge":
                target_id = dec["merge_into"]
                existing = registry.items[target_id]
                new_aliases = [a for a in cand.get("aliases", []) if a not in existing.get("aliases", [])]
                merge_set_fields: dict[str, Any] = {"last_seen": now_iso}
                if (
                    existing.get("kind") == "paper"
                    and existing.get("status") in {"must-read", "watchlist"}
                    and existing.get("code_status") != "released"
                    and cand.get("detected_github_urls")
                ):
                    new_repos = _extract_new_github_repo_urls(
                        cand.get("detected_github_urls") or [], existing.get("code_url")
                    )
                    if new_repos:
                        merge_set_fields["code_url"] = new_repos[0][1]
                        merge_set_fields["next_code_check_at"] = now_iso
                registry.update_item(
                    target_id,
                    run_id=args.run,
                    add_aliases=new_aliases or None,
                    add_sources=[{"source": cand.get("source"), "url": cand.get("url"), "seen_at": now_iso}],
                    set_fields=merge_set_fields,
                )
                touched_item_ids.add(target_id)

            elif action == "milestone_update":
                target_id = dec["milestone_into"] if "milestone_into" in dec else dec["merge_into"]
                existing = registry.items[target_id]
                ev_id = cand.get("event_id") or f"milestone:{target_id}:{biz_date}:{dec['candidate_id']}"
                upd_entry = {
                    "event_id": ev_id,
                    "date": biz_date,
                    "ts": now_iso,
                    "type": cand.get("milestone_type", "milestone"),
                    "note": str(dec.get("milestone_note") or dec.get("one_liner") or cand.get("snippet", ""))[:400],
                    "url": cand.get("url"),
                }
                set_fields: dict[str, Any] = {"last_seen": now_iso}
                if dec.get("code_status"):
                    set_fields["code_status"] = dec["code_status"]
                    if dec["code_status"] == "released":
                        set_fields["next_code_check_at"] = None
                elif cand.get("code_status"):
                    set_fields["code_status"] = cand["code_status"]
                    if cand["code_status"] == "released":
                        set_fields["next_code_check_at"] = None
                if dec.get("code_url") or cand.get("code_url"):
                    set_fields["code_url"] = dec.get("code_url") or cand.get("code_url")
                if dec.get("license") or cand.get("license"):
                    set_fields["license"] = dec.get("license") or cand.get("license")
                if dec.get("venue") or cand.get("venue"):
                    set_fields["venue"] = dec.get("venue") or cand.get("venue")
                if cand.get("arxiv_version"):
                    set_fields["arxiv_version"] = cand["arxiv_version"]
                # Allow promoting a previously watchlist/skipped item on major milestone
                if dec["status"] in {"must-read", "watchlist"} and existing.get("status") == "skipped":
                    set_fields["status"] = dec["status"]
                    set_fields["status_reason"] = dec["status_reason"]
                new_aliases = [a for a in cand.get("aliases", []) if a not in existing.get("aliases", [])]
                updated_item = registry.update_item(
                    target_id,
                    run_id=args.run,
                    add_aliases=new_aliases or None,
                    add_updates=[upd_entry],
                    set_fields=set_fields,
                )
                touched_item_ids.add(target_id)
                milestones_out.append((updated_item, upd_entry))

        # 4. Flush registry & advance watermarks ONLY for healthy sources
        if registry.flush() > 0:
            changed_files.append("state/registry.jsonl")

        for sname, sinfo in cand_doc.get("source_health", {}).items():
            if not isinstance(sinfo, dict):
                continue
            if sinfo.get("status") == "degraded":
                cursors.set_source_degraded(sname, error=str(sinfo.get("error") or "unknown"))
        for sname, winfo in cand_doc.get("pending_watermarks", {}).items():
            if isinstance(winfo, dict) and winfo.get("watermark_utc"):
                cursors.set_source_success(sname, watermark_utc=winfo["watermark_utc"], extra=winfo.get("extra"))
        cursors.set_meta("last_apply_business_date", biz_date)
        cursors.set_meta("last_apply_run_id", args.run)

        # 5. Render touched item cards deterministically
        for iid in sorted(touched_item_ids):
            item = registry.items[iid]
            card_rel = item["card_path"]
            if write_if_changed(cfg.repo_root / card_rel, render_item_card(item)):
                changed_files.append(card_rel)

        # 6. Render daily digest (overwrite by date — idempotent)
        digest_rel = f"digests/{biz_date}.md"
        digest_md = render_daily_digest(
            biz_date=biz_date,
            run_id=args.run,
            executive_note=str(dec_doc.get("executive_note") or ""),
            must_reads=must_reads,
            milestones=milestones_out,
            watchlist=watchlist,
            ecosystem=ecosystem,
            skipped=skipped,
            silent_merges=len(cand_doc.get("silent_merges", [])),
            source_health=cand_doc.get("source_health", {}),
            last_run_gap_days=last_run_gap_days,
        )
        if write_if_changed(cfg.repo_root / digest_rel, digest_md):
            changed_files.append(digest_rel)

        # 7. Auto-generate weekly rollup on Sunday OR if a weekly rollup is overdue
        latest_weekly = cursors.get_meta("last_weekly_path")
        biz_dt = datetime.strptime(biz_date, "%Y-%m-%d")
        week_label = iso_week_label(biz_date)
        need_weekly = args.weekly or biz_dt.weekday() == 6 or (
            cursors.get_meta("last_weekly_label") not in (None, week_label)
            and (last_run_gap_days or 0) >= 7
        )
        if need_weekly:
            weekly_rel, weekly_md = render_weekly_rollup(biz_date=biz_date, registry=registry)
            if write_if_changed(cfg.repo_root / weekly_rel, weekly_md):
                changed_files.append(weekly_rel)
            latest_weekly = weekly_rel
            cursors.set_meta("last_weekly_label", week_label)
            cursors.set_meta("last_weekly_path", weekly_rel)

        cursors.save()
        changed_files.append("state/cursors.json")

        # 8. Regenerate deterministic indexes & README latest links
        changed_files.extend(render_indexes(cfg.repo_root, registry, cfg))
        if update_readme_latest(cfg.repo_root, latest_digest=digest_rel, latest_weekly=latest_weekly):
            changed_files.append("README.md")

        # 9. Guardrail scan + commit + optional push
        if args.no_commit:
            violations = scan_paths(cfg.repo_root, sorted(set(changed_files)), cfg, apply_only_paths=True)
            if violations:
                print("Guardrail blocked apply:\n" + "\n".join(violations), file=sys.stderr)
                return 3
            git_res = {"committed_sha": None, "staged_count": 0, "pushed": False, "push_note": "no-commit mode"}
        else:
            git_res = commit_and_push_apply(
                cfg.repo_root,
                changed_files,
                f"radar({biz_date}): daily digest & {len(touched_item_ids)} archive updates",
                cfg,
                push=args.push,
            )

        state.update(
            {
                "run_id": args.run,
                "business_date": biz_date,
                "stage": "pushed" if git_res["pushed"] else "applied",
                "committed_sha": git_res["committed_sha"],
                "digest_path": digest_rel,
                "weekly_path": latest_weekly if need_weekly else None,
                "updated_at_utc": iso_utc(),
            }
        )
        atomic_write_json(state_path, state)

        print(
            json.dumps(
                {
                    "run_id": args.run,
                    "business_date": biz_date,
                    "digest_path": digest_rel,
                    "weekly_path": latest_weekly if need_weekly else None,
                    "must_read_count": len(must_reads),
                    "milestone_count": len(milestones_out),
                    "watchlist_count": len(watchlist),
                    "ecosystem_count": len(ecosystem),
                    "skipped_count": len(skipped),
                    "changed_files_count": len(set(changed_files)),
                    **git_res,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0


def cmd_guard(cfg: RadarConfig, args: argparse.Namespace) -> int:
    if args.staged:
        paths = get_staged_files(cfg.repo_root)
    else:
        paths = get_tracked_and_untracked_files(cfg.repo_root)
    violations = scan_paths(cfg.repo_root, paths, cfg, apply_only_paths=args.apply_only)
    if violations:
        print("GUARDRAIL VIOLATIONS:\n" + "\n".join(violations), file=sys.stderr)
        return 1
    print(f"Guardrail OK ({len(paths)} files checked).")
    return 0


def cmd_compact(cfg: RadarConfig, args: argparse.Namespace) -> int:
    with run_lock(cfg.repo_root / "state" / "run.lock"):
        reg = Registry.load(cfg.repo_root / "state" / "registry.jsonl")
        n = reg.compact()
        print(f"Compacted state/registry.jsonl to {n} canonical snapshots.")
        return 0


def cmd_status(cfg: RadarConfig, args: argparse.Namespace) -> int:
    reg = Registry.load(cfg.repo_root / "state" / "registry.jsonl")
    cursors = CursorStore.load(cfg.repo_root / "state" / "cursors.json")
    by_status: dict[str, int] = {}
    for item in reg.items.values():
        st = str(item.get("status", "unknown"))
        by_status[st] = by_status.get(st, 0) + 1
    out = {
        "total_items": len(reg.items),
        "by_status": by_status,
        "due_milestones": len(reg.due_milestone_items()),
        "last_apply_business_date": cursors.get_meta("last_apply_business_date"),
        "degraded_sources": [
            k for k, v in cursors.data.get("sources", {}).items() if isinstance(v, dict) and v.get("status") == "degraded"
        ],
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


def cmd_sync_profile_hint(cfg: RadarConfig, args: argparse.Namespace) -> int:
    """
    LOCAL-ONLY MANUAL HELPER (never run inside the public Orca Bot).
    Reads local project README headings & recent commit subjects configured in config/local.toml
    and prints high-level review hints to stdout without modifying any file.
    """
    mapping = cfg.local.get("local_profile_hint", {}) if isinstance(cfg.local, dict) else {}
    if not mapping:
        print("No [local_profile_hint] paths configured in config/local.toml. Nothing to inspect.")
        return 0
    for proj_key, raw_path in mapping.items():
        p = Path(str(raw_path))
        print(f"=== Local Hint for {proj_key} ===")
        if not p.exists():
            print("  (path not present on this machine — skipped)")
            continue
        readme = p / "README.md"
        if readme.exists():
            headings = [ln.strip() for ln in readme.read_text(encoding="utf-8", errors="replace").splitlines() if ln.startswith("#")]
            print("  README headings (first 10):", headings[:10])
        log_proc = run_git(p, ["log", "-n", "5", "--pretty=format:%ad %s", "--date=short"], check=False)
        if log_proc.returncode == 0 and log_proc.stdout.strip():
            print("  Recent commits:")
            for line in log_proc.stdout.splitlines():
                print("   -", line)
    print("\nReview the output above and manually update config/projects.toml with sanitized topics only.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="radar", description="3dgs-radar deterministic CLI")
    parser.add_argument("--repo", default=None, help="Path to 3dgs-radar repository (defaults to cwd)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("precheck", help="Check repo health, lock, registry integrity, and config")

    p_fetch = sub.add_parser("fetch", help="Fetch sources, poll milestones, dedup, and freeze candidates.json")
    p_fetch.add_argument("--run", default=None, help="Explicit run ID")
    p_fetch.add_argument("--date", default=None, help="Override Shanghai business date YYYY-MM-DD")
    p_fetch.add_argument("--backfill-days", type=int, default=None, help="Force N-day backfill window")
    p_fetch.add_argument("--offline-fixture", default=None, help="Load fixture JSON instead of network calls (for drills)")

    p_ingest = sub.add_parser("ingest", help="Ingest extra ad-hoc items through the same dedup gate")
    p_ingest.add_argument("--run", required=True)
    p_ingest.add_argument("--file", required=True)

    p_hyd = sub.add_parser("hydrate", help="Fetch truncated full-text/README/PR diff for selected candidates")
    p_hyd.add_argument("--run", required=True)
    p_hyd.add_argument("--ids", required=True, help="Comma-separated candidate_ids")

    p_apply = sub.add_parser("apply", help="Validate decisions.json, update registry, render Markdown, guard, commit/push")
    p_apply.add_argument("--run", required=True)
    p_apply.add_argument("--push", action="store_true", help="Push to origin after guardrail and commit")
    p_apply.add_argument("--no-commit", action="store_true", help="Render & guard without creating a git commit")
    p_apply.add_argument("--weekly", action="store_true", help="Force weekly rollup generation")
    p_apply.add_argument("--force", action="store_true", help="Re-apply even if state.json says pushed")

    p_guard = sub.add_parser("guard", help="Run public-repo privacy & whitelist guardrail")
    p_guard.add_argument("--staged", action="store_true", help="Check git staged files only")
    p_guard.add_argument("--apply-only", action="store_true", help="Enforce strict automated apply output paths")

    sub.add_parser("compact", help="Compact state/registry.jsonl into sorted canonical snapshots")
    sub.add_parser("status", help="Show registry stats, degraded sources, and due milestones")
    sub.add_parser("sync-profile-hint", help="Local-only manual helper to review local project README/commits")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    cfg = load_config(Path(args.repo) if args.repo else None)
    handlers = {
        "precheck": cmd_precheck,
        "fetch": cmd_fetch,
        "ingest": cmd_ingest,
        "hydrate": cmd_hydrate,
        "apply": cmd_apply,
        "guard": cmd_guard,
        "compact": cmd_compact,
        "status": cmd_status,
        "sync-profile-hint": cmd_sync_profile_hint,
    }
    try:
        return handlers[args.command](cfg, args)
    except LockError as exc:
        print(f"Lock error: {exc}", file=sys.stderr)
        return 4
