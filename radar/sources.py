from __future__ import annotations

import email.utils
import json
import re
import urllib.error
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from typing import Any

from radar.config import HttpClient, RadarConfig
from radar.registry import CursorStore, Registry, compute_next_check_at
from radar.utils import (
    canonicalize_url,
    extract_arxiv_id,
    extract_github_repo,
    extract_github_urls_from_text,
    iso_utc,
    parse_iso_utc,
    sha256_text,
    utc_now,
)

ARXIV_NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
}
RSS_ARXIV_NS = "{http://arxiv.org/schemas/atom}"

STRONG_3DGS_ANCHORS = (
    "gaussian splatting",
    "3dgs",
    "4dgs",
    "2dgs",
    "3dgut",
    "gsplat",
    "supersplat",
    "splat-transform",
    "khr_gaussian_splatting",
    "3d gaussian",
    "4d gaussian",
)

CODE_EXTENSIONS = frozenset(
    {
        ".py",
        ".cu",
        ".cuh",
        ".cpp",
        ".cc",
        ".cxx",
        ".c",
        ".h",
        ".hpp",
        ".rs",
        ".js",
        ".ts",
        ".tsx",
        ".mjs",
        ".glsl",
        ".wgsl",
        ".hlsl",
        ".metal",
        ".sh",
    }
)

PLACEHOLDER_RE = re.compile(
    r"\b(coming soon|will be released|to be released|stay tuned|under construction|code will be available)\b",
    re.IGNORECASE,
)

DEFAULT_GITHUB_RADAR_SPAM_PATTERNS = (
    r"\bblender[-_\s]?\d",
    r"\bhoudini[-_\s]?\d",
    r"\bphotoshop\b",
    r"\bpremiere\b",
    r"\bafter[-_\s]?effects\b",
    r"\bautocad\b",
    r"\bcinema[-_\s]?4d\b",
    r"\bzbrush\b",
    r"\b(crack(?:ed)?|keygen|serial[-_\s]?key|activation[-_\s]?key|free[-_\s]?download|full[-_\s]?version|pre[-_\s]?activated|repack)\b",
)


def strip_html(raw: str) -> str:
    text = re.sub(r"<script[^>]*>.*?</script>", " ", raw, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<style[^>]*>.*?</style>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def parse_rfc2822_or_iso(raw: str | None) -> datetime | None:
    if not raw:
        return None
    dt = parse_iso_utc(raw)
    if dt is not None:
        return dt
    try:
        parsed = email.utils.parsedate_to_datetime(raw.strip())
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
        return parsed.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None


def matches_recall(text: str, cfg: RadarConfig, *, strict_robotics: bool = False) -> list[str]:
    """Return matched positive phrases, or empty list if filtered out."""
    haystack = text.lower()
    recall_cfg = cfg.sources.get("recall", {})
    positives = [str(p).lower() for p in recall_cfg.get("positive_phrases", [])]
    negatives = [str(n).lower() for n in recall_cfg.get("negative_phrases", [])]
    hard_negatives = [str(n).lower() for n in recall_cfg.get("hard_negative_phrases", [])]

    if any(hneg and hneg in haystack for hneg in hard_negatives):
        return []
    matched_pos = [p for p in positives if p in haystack]
    if not matched_pos:
        return []
    has_strong = any(anchor in haystack for anchor in STRONG_3DGS_ANCHORS)
    if strict_robotics and not has_strong and not any(
        k in haystack for k in ("pose-free", "bundle adjustment", "structure-from-motion", "vggt", "mast3r")
    ):
        return []
    if not has_strong and any(neg and neg in haystack for neg in negatives):
        return []
    return matched_pos


def build_paper_aliases(
    *,
    arxiv_id: str | None = None,
    doi: str | None = None,
    url: str | None = None,
) -> list[str]:
    aliases: list[str] = []
    if arxiv_id:
        parsed = extract_arxiv_id(arxiv_id)
        if parsed:
            aliases.append(f"arxiv:{parsed[0]}")
    if doi:
        clean_doi = doi.strip().lower()
        arx = extract_arxiv_id(clean_doi)
        if arx:
            aliases.append(f"arxiv:{arx[0]}")
        elif clean_doi:
            aliases.append(f"doi:{clean_doi}")
    if url:
        norm = canonicalize_url(url)
        if norm:
            arx = extract_arxiv_id(norm)
            if arx:
                aliases.append(f"arxiv:{arx[0]}")
            else:
                aliases.append(f"url:{norm}")
    return list(dict.fromkeys(aliases))


def parse_arxiv_rss_xml(xml_text: str, cfg: RadarConfig) -> list[dict[str, Any]]:
    """Parse official arXiv RSS feed including announce_type (new/cross/replace)."""
    root = ET.fromstring(xml_text)
    items: list[dict[str, Any]] = []
    for node in root.findall(".//item"):
        title = re.sub(r"\s+", " ", (node.findtext("title") or "")).strip()
        link = (node.findtext("link") or "").strip()
        desc = strip_html(node.findtext("description") or "")
        # arXiv RSS puts "arXiv:2612.01234v1 Announce Type: new Abstract: ..." in description
        abstract = desc
        m_abs = re.search(r"Abstract:\s*(.*)", desc, flags=re.IGNORECASE)
        if m_abs:
            abstract = m_abs.group(1).strip()
        announce_type = (node.findtext(f"{RSS_ARXIV_NS}announce_type") or "").strip().lower()
        if not announce_type:
            m_type = re.search(r"Announce Type:\s*([a-z\-]+)", desc, flags=re.IGNORECASE)
            announce_type = m_type.group(1).lower() if m_type else "new"
        pub_dt = parse_rfc2822_or_iso(node.findtext("pubDate"))
        categories = [c.text.strip() for c in node.findall("category") if c.text and c.text.strip()]
        arx = extract_arxiv_id(link) or extract_arxiv_id(node.findtext("guid") or "")
        if not arx:
            continue
        base_id, ver = arx
        strict_ro = bool(categories) and all(c.startswith("cs.RO") for c in categories)
        matched = matches_recall(f"{title} {abstract}", cfg, strict_robotics=strict_ro)
        if not matched:
            continue
        gh_urls = extract_github_urls_from_text(abstract)
        items.append(
            {
                "kind": "paper",
                "title": title,
                "url": f"https://arxiv.org/abs/{base_id}",
                "aliases": build_paper_aliases(arxiv_id=base_id, url=link),
                "source": "arxiv_rss",
                "published_utc": iso_utc(pub_dt) if pub_dt else None,
                "announced_utc": iso_utc(pub_dt) if pub_dt else iso_utc(),
                "announce_type": announce_type,
                "arxiv_id": base_id,
                "arxiv_version": ver or 1,
                "categories": categories,
                "snippet": abstract[:1800],
                "matched_keywords": matched,
                "detected_github_urls": gh_urls,
            }
        )
    return items


def parse_arxiv_api_xml(xml_text: str, cfg: RadarConfig, *, since_utc: datetime) -> list[dict[str, Any]]:
    """Parse arXiv Atom API response for cold-start backfill and multi-day catch-up."""
    root = ET.fromstring(xml_text)
    items: list[dict[str, Any]] = []
    for entry in root.findall("atom:entry", ARXIV_NS):
        raw_id = (entry.findtext("atom:id", default="", namespaces=ARXIV_NS) or "").strip()
        arx = extract_arxiv_id(raw_id)
        if not arx:
            continue
        base_id, ver = arx
        title = re.sub(r"\s+", " ", (entry.findtext("atom:title", default="", namespaces=ARXIV_NS) or "")).strip()
        summary = re.sub(r"\s+", " ", (entry.findtext("atom:summary", default="", namespaces=ARXIV_NS) or "")).strip()
        comment = re.sub(r"\s+", " ", (entry.findtext("arxiv:comment", default="", namespaces=ARXIV_NS) or "")).strip()
        journal_ref = re.sub(
            r"\s+", " ", (entry.findtext("arxiv:journal_ref", default="", namespaces=ARXIV_NS) or "")
        ).strip()
        doi = (entry.findtext("arxiv:doi", default="", namespaces=ARXIV_NS) or "").strip() or None
        pub_dt = parse_iso_utc(entry.findtext("atom:published", default="", namespaces=ARXIV_NS))
        upd_dt = parse_iso_utc(entry.findtext("atom:updated", default="", namespaces=ARXIV_NS))
        effective_dt = upd_dt or pub_dt
        if effective_dt and effective_dt < since_utc:
            continue
        categories = [
            c.attrib.get("term", "")
            for c in entry.findall("atom:category", ARXIV_NS)
            if c.attrib.get("term")
        ]
        strict_ro = bool(categories) and all(c.startswith("cs.RO") for c in categories)
        matched = matches_recall(f"{title} {summary} {comment}", cfg, strict_robotics=strict_ro)
        if not matched:
            continue
        gh_urls = extract_github_urls_from_text(f"{summary} {comment}")
        items.append(
            {
                "kind": "paper",
                "title": title,
                "url": f"https://arxiv.org/abs/{base_id}",
                "aliases": build_paper_aliases(arxiv_id=base_id, doi=doi, url=raw_id),
                "source": "arxiv_api",
                "published_utc": iso_utc(pub_dt) if pub_dt else None,
                "updated_utc": iso_utc(upd_dt) if upd_dt else None,
                "announce_type": "replace" if (ver and ver > 1) else "new",
                "arxiv_id": base_id,
                "arxiv_version": ver or 1,
                "categories": categories,
                "comment": comment or None,
                "journal_ref": journal_ref or None,
                "snippet": summary[:1800],
                "matched_keywords": matched,
                "detected_github_urls": gh_urls,
            }
        )
    return items


def collect_arxiv(
    client: HttpClient,
    cfg: RadarConfig,
    cursors: CursorStore,
    *,
    now: datetime,
    force_backfill_days: int | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    arx_cfg = cfg.sources.get("arxiv", {})
    if not arx_cfg.get("enabled", True):
        return [], {"status": "disabled", "count": 0}

    cursor = cursors.get_source("arxiv")
    last_ok = parse_iso_utc(cursor.get("last_success_utc"))
    cold_days = int(cfg.sources.get("general", {}).get("cold_start_days", 7))
    max_catchup = int(cfg.sources.get("general", {}).get("max_catchup_days", 14))
    need_api_backfill = force_backfill_days is not None or last_ok is None or (now - last_ok) > timedelta(hours=36)

    items: list[dict[str, Any]] = []
    errors: list[str] = []
    by_arxiv: dict[str, dict[str, Any]] = {}

    # 1. Primary daily announcement RSS
    rss_url = str(arx_cfg.get("rss_url", "https://rss.arxiv.org/rss/cs.CV+cs.GR+cs.RO"))
    try:
        rss_xml, _ = client.get_text(rss_url, bucket="arxiv", min_interval_sec=3.1)
        for item in parse_arxiv_rss_xml(rss_xml, cfg):
            by_arxiv[item["arxiv_id"]] = item
    except Exception as exc:
        errors.append(f"rss: {exc}")

    # 2. API backfill for cold start or multi-day downtime
    if need_api_backfill:
        days = force_backfill_days if force_backfill_days is not None else (
            cold_days if last_ok is None else min(max_catchup, max(2, int((now - last_ok).total_seconds() // 86400) + 2))
        )
        since_utc = now - timedelta(days=days)
        api_url = str(arx_cfg.get("api_url", "https://export.arxiv.org/api/query"))
        min_int = max(3.1, float(arx_cfg.get("api_min_interval_sec", 3.1)))
        max_res = int(arx_cfg.get("api_max_results_per_query", 120))
        query = (
            '(cat:cs.CV OR cat:cs.GR OR cat:cs.RO) AND '
            '(all:"gaussian splatting" OR all:"3dgs" OR all:"4dgs" OR all:"3d gaussian" '
            'OR all:"4d gaussian" OR all:"pose-free" OR all:"structure-from-motion" OR all:"vggt")'
        )
        params = urllib.parse.urlencode(
            {
                "search_query": query,
                "start": 0,
                "max_results": max_res,
                "sortBy": "submittedDate",
                "sortOrder": "descending",
            }
        )
        try:
            api_xml, _ = client.get_text(f"{api_url}?{params}", bucket="arxiv", min_interval_sec=min_int)
            for item in parse_arxiv_api_xml(api_xml, cfg, since_utc=since_utc):
                if item["arxiv_id"] not in by_arxiv:
                    by_arxiv[item["arxiv_id"]] = item
                else:
                    # Enrich RSS item with API metadata (comment / journal_ref / published_utc)
                    existing = by_arxiv[item["arxiv_id"]]
                    existing["published_utc"] = item.get("published_utc") or existing.get("published_utc")
                    existing["comment"] = item.get("comment")
                    existing["journal_ref"] = item.get("journal_ref")
                    existing["aliases"] = list(dict.fromkeys([*existing["aliases"], *item["aliases"]]))
                    existing["detected_github_urls"] = list(
                        dict.fromkeys([*existing.get("detected_github_urls", []), *item.get("detected_github_urls", [])])
                    )
        except Exception as exc:
            errors.append(f"api: {exc}")

    items = list(by_arxiv.values())
    if errors and not items:
        return [], {"status": "degraded", "error": "; ".join(errors), "count": 0}
    return items, {
        "status": "degraded" if errors else "ok",
        "error": "; ".join(errors) if errors else None,
        "count": len(items),
        "watermark_utc": iso_utc(now),
    }


def collect_huggingface_daily(
    client: HttpClient,
    cfg: RadarConfig,
    cursors: CursorStore,
    *,
    now: datetime,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    hf_cfg = cfg.sources.get("huggingface_daily", {})
    if not hf_cfg.get("enabled", True):
        return [], {"status": "disabled", "count": 0}
    api_url = str(hf_cfg.get("api_url", "https://huggingface.co/api/daily_papers"))
    try:
        payload, _ = client.get_json(api_url, bucket="hf", min_interval_sec=1.0)
    except Exception as exc:
        return [], {"status": "degraded", "error": str(exc), "count": 0}

    items: list[dict[str, Any]] = []
    if not isinstance(payload, list):
        return [], {"status": "degraded", "error": "Unexpected HF daily_papers payload", "count": 0}

    for row in payload:
        if not isinstance(row, dict):
            continue
        paper = row.get("paper") if isinstance(row.get("paper"), dict) else row
        arxiv_raw = str(paper.get("id") or "")
        arx = extract_arxiv_id(arxiv_raw)
        if not arx:
            continue
        base_id, _ = arx
        title = str(row.get("title") or paper.get("title") or "").strip()
        summary = str(row.get("summary") or paper.get("summary") or "").strip()
        matched = matches_recall(f"{title} {summary}", cfg)
        if not matched:
            continue
        gh_repo = str(paper.get("githubRepo") or row.get("githubRepo") or "").strip()
        gh_urls = list(dict.fromkeys(([gh_repo] if gh_repo else []) + extract_github_urls_from_text(summary)))
        items.append(
            {
                "kind": "paper",
                "title": title,
                "url": f"https://arxiv.org/abs/{base_id}",
                "aliases": build_paper_aliases(arxiv_id=base_id, url=f"https://huggingface.co/papers/{base_id}"),
                "source": "huggingface_daily",
                "published_utc": str(row.get("publishedAt") or paper.get("publishedAt") or iso_utc(now)),
                "arxiv_id": base_id,
                "upvotes": int(paper.get("upvotes") or row.get("upvotes") or 0),
                "snippet": summary[:1800],
                "matched_keywords": matched,
                "detected_github_urls": gh_urls,
            }
        )
    return items, {"status": "ok", "count": len(items), "watermark_utc": iso_utc(now)}


def is_nontrivial_pr(
    pr: dict[str, Any],
    repo_cfg: dict[str, Any],
    gh_cfg: dict[str, Any],
    *,
    pr_files: list[dict[str, Any]] | None = None,
) -> tuple[bool, str]:
    """Deterministic filter for merged PRs across vertical and broad repositories."""
    user = (pr.get("user") or {}).get("login") or ""
    bots = {str(b).lower() for b in gh_cfg.get("bot_authors", [])}
    if user.lower() in bots or user.lower().endswith("[bot]"):
        return False, "bot_author"

    title = str(pr.get("title") or "")
    body = str(pr.get("body") or "")
    labels = [str(lb.get("name") or "").lower() for lb in pr.get("labels", []) if isinstance(lb, dict)]
    tier = str(repo_cfg.get("tier", "vertical"))

    if tier == "broad":
        keywords = [str(k).lower() for k in repo_cfg.get("pr_keywords", [])]
        haystack = f"{title} {body} {' '.join(labels)}".lower()
        if not any(kw in haystack for kw in keywords):
            return False, "broad_keyword_miss"
        return True, "broad_keyword_match"

    # Vertical 3DGS repo: filter out docs/CI-only churn
    if re.match(r"^(docs|chore|ci|style|build\(deps\))\b", title.strip(), flags=re.IGNORECASE):
        return False, "trivial_prefix"

    if pr_files is not None and pr_files:
        ignored_prefixes = [str(p).lower() for p in gh_cfg.get("ignored_pr_paths", [])]
        substantive_files = []
        total_changes = 0
        for fobj in pr_files:
            fname = str(fobj.get("filename") or "")
            low = fname.lower()
            if low.endswith(".md") or any(low.startswith(pref) or low == pref for pref in ignored_prefixes):
                continue
            substantive_files.append(fname)
            total_changes += int(fobj.get("additions") or 0) + int(fobj.get("deletions") or 0)
        if not substantive_files:
            return False, "docs_only"
        min_lines = int(gh_cfg.get("non_trivial_pr_min_lines", 40))
        if total_changes < min_lines and not any(lb in {"feature", "enhancement", "performance", "breaking"} for lb in labels):
            return False, "small_diff"
    return True, "vertical_substantive"


def collect_github_repos(
    client: HttpClient,
    cfg: RadarConfig,
    cursors: CursorStore,
    *,
    now: datetime,
    force_backfill_days: int | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    gh_cfg = cfg.sources.get("github", {})
    if not gh_cfg.get("enabled", True):
        return [], {"status": "disabled", "count": 0}

    api_base = str(gh_cfg.get("api_base", "https://api.github.com")).rstrip("/")
    headers = client.github_headers()
    cold_days = int(cfg.sources.get("general", {}).get("cold_start_days", 7))
    max_catchup = int(cfg.sources.get("general", {}).get("max_catchup_days", 14))
    all_items: list[dict[str, Any]] = []
    per_repo_status: dict[str, Any] = {}
    degraded_repos: list[str] = []

    for repo_cfg in gh_cfg.get("repos", []):
        full_name = str(repo_cfg["repo"])
        source_key = f"github_repo:{full_name.lower()}"
        cursor = cursors.get_source(source_key)
        last_ok = parse_iso_utc(cursor.get("last_success_utc"))
        if force_backfill_days is not None:
            since = now - timedelta(days=force_backfill_days)
        elif last_ok is None:
            since = now - timedelta(days=cold_days)
        else:
            since = max(last_ok - timedelta(minutes=15), now - timedelta(days=max_catchup))

        try:
            repo_meta, _ = client.get_json(f"{api_base}/repos/{full_name}", headers=headers, bucket="github", min_interval_sec=0.25)
            repo_id = int(repo_meta["id"])
            repo_license = (repo_meta.get("license") or {}).get("spdx_id")
            repo_items: list[dict[str, Any]] = []
            seen_tags: set[str] = set()

            if repo_cfg.get("track_releases", True):
                releases, _ = client.get_json(
                    f"{api_base}/repos/{full_name}/releases?per_page=8",
                    headers=headers,
                    bucket="github",
                    min_interval_sec=0.25,
                )
                for rel in releases if isinstance(releases, list) else []:
                    if rel.get("draft"):
                        continue
                    pub = parse_iso_utc(rel.get("published_at") or rel.get("created_at"))
                    if pub and pub < since:
                        continue
                    tag = str(rel.get("tag_name") or "").strip()
                    if not tag:
                        continue
                    seen_tags.add(tag)
                    rel_url = str(rel.get("html_url") or f"https://github.com/{full_name}/releases/tag/{tag}")
                    repo_items.append(
                        {
                            "kind": "release",
                            "title": f"{full_name} {tag}: {rel.get('name') or tag}",
                            "url": rel_url,
                            "aliases": [
                                f"github_event:{repo_id}#release:{tag}",
                                f"url:{canonicalize_url(rel_url)}",
                            ],
                            "source": source_key,
                            "repo": full_name,
                            "repo_id": repo_id,
                            "tag": tag,
                            "license": repo_license,
                            "published_utc": iso_utc(pub) if pub else iso_utc(now),
                            "snippet": str(rel.get("body") or "")[:1800],
                            "hint_projects": list(repo_cfg.get("projects", [])),
                        }
                    )

            if repo_cfg.get("track_tags", False):
                tags, _ = client.get_json(
                    f"{api_base}/repos/{full_name}/tags?per_page=5",
                    headers=headers,
                    bucket="github",
                    min_interval_sec=0.25,
                )
                prev_tags = set(cursor.get("known_tags", []))
                current_tags: list[str] = []
                for tg in tags if isinstance(tags, list) else []:
                    tname = str(tg.get("name") or "").strip()
                    if not tname:
                        continue
                    current_tags.append(tname)
                    # Only emit untagged-release tags when we already have a baseline cursor (avoids cold-start spam)
                    if last_ok is not None and tname not in seen_tags and tname not in prev_tags:
                        turl = f"https://github.com/{full_name}/releases/tag/{tname}"
                        repo_items.append(
                            {
                                "kind": "release",
                                "title": f"{full_name} tag {tname}",
                                "url": turl,
                                "aliases": [f"github_event:{repo_id}#tag:{tname}", f"url:{canonicalize_url(turl)}"],
                                "source": source_key,
                                "repo": full_name,
                                "repo_id": repo_id,
                                "tag": tname,
                                "license": repo_license,
                                "published_utc": iso_utc(now),
                                "snippet": f"New Git tag {tname} detected on {full_name} (no GitHub Release body).",
                                "hint_projects": list(repo_cfg.get("projects", [])),
                            }
                        )
                extra_cursor = {"known_tags": list(dict.fromkeys([*current_tags, *list(prev_tags)]))[:30]}
            else:
                extra_cursor = {}

            if repo_cfg.get("track_prs", False):
                pr_per_page = min(100, max(1, int(gh_cfg.get("pr_per_page", 50))))
                pr_max_pages = max(1, int(repo_cfg.get("pr_max_pages", gh_cfg.get("pr_max_pages", 4))))
                seen_pr_nums: set[int] = set()
                for page in range(1, pr_max_pages + 1):
                    prs, _ = client.get_json(
                        f"{api_base}/repos/{full_name}/pulls?state=closed&sort=updated&direction=desc&per_page={pr_per_page}&page={page}",
                        headers=headers,
                        bucket="github",
                        min_interval_sec=0.25,
                    )
                    if not isinstance(prs, list) or not prs:
                        break
                    reached_cutoff = False
                    for pr in prs:
                        updated_at = parse_iso_utc(pr.get("updated_at"))
                        if updated_at is not None and updated_at < since:
                            reached_cutoff = True
                            break
                        merged_at = parse_iso_utc(pr.get("merged_at"))
                        if not merged_at or merged_at < since:
                            continue
                        pr_num = int(pr["number"])
                        if pr_num in seen_pr_nums:
                            continue
                        seen_pr_nums.add(pr_num)
                        ok_basic, _ = is_nontrivial_pr(pr, repo_cfg, gh_cfg, pr_files=None)
                        if not ok_basic:
                            continue
                        pr_files = None
                        if repo_cfg.get("tier") == "vertical":
                            try:
                                files_json, _ = client.get_json(
                                    f"{api_base}/repos/{full_name}/pulls/{pr_num}/files?per_page=30",
                                    headers=headers,
                                    bucket="github",
                                    min_interval_sec=0.25,
                                )
                                if isinstance(files_json, list):
                                    pr_files = files_json
                            except Exception:
                                pr_files = None
                            ok_deep, _ = is_nontrivial_pr(pr, repo_cfg, gh_cfg, pr_files=pr_files)
                            if not ok_deep:
                                continue
                        pr_url = str(pr.get("html_url") or f"https://github.com/{full_name}/pull/{pr_num}")
                        repo_items.append(
                            {
                                "kind": "pr",
                                "title": f"{full_name} PR #{pr_num}: {pr.get('title') or ''}",
                                "url": pr_url,
                                "aliases": [
                                    f"github_event:{repo_id}#pr:{pr_num}",
                                    f"url:{canonicalize_url(pr_url)}",
                                ],
                                "source": source_key,
                                "repo": full_name,
                                "repo_id": repo_id,
                                "pr_number": pr_num,
                                "license": repo_license,
                                "published_utc": iso_utc(merged_at),
                                "snippet": str(pr.get("body") or "")[:1800],
                                "hint_projects": list(repo_cfg.get("projects", [])),
                            }
                        )
                    if reached_cutoff or len(prs) < pr_per_page:
                        break

            all_items.extend(repo_items)
            per_repo_status[source_key] = {
                "status": "ok",
                "count": len(repo_items),
                "watermark_utc": iso_utc(now),
                "extra": extra_cursor,
            }
        except Exception as exc:
            degraded_repos.append(full_name)
            per_repo_status[source_key] = {"status": "degraded", "error": str(exc), "count": 0}

    return all_items, {
        "status": "degraded" if degraded_repos else "ok",
        "count": len(all_items),
        "degraded_repos": degraded_repos,
        "per_repo": per_repo_status,
    }


def is_spam_github_repo(repo: dict[str, Any], cfg: RadarConfig) -> tuple[bool, str]:
    """Deterministic guard rejecting commercial-software crack/SEO-spam repositories."""
    radar_cfg = cfg.sources.get("github", {}).get("radar", {})
    raw_patterns = radar_cfg.get("spam_patterns")
    patterns = list(raw_patterns) if isinstance(raw_patterns, list) and raw_patterns else list(DEFAULT_GITHUB_RADAR_SPAM_PATTERNS)

    full_name = str(repo.get("full_name") or "")
    desc = str(repo.get("description") or "")
    topics = [str(t) for t in repo.get("topics", [])]
    haystack = f"{full_name} {desc} {' '.join(topics)}"

    for pat in patterns:
        if re.search(str(pat), haystack, flags=re.IGNORECASE):
            return True, "spam_pattern_match"

    language = repo.get("language")
    license_obj = repo.get("license")
    license_id = (license_obj or {}).get("spdx_id") if isinstance(license_obj, dict) else None
    if not language and not license_id:
        desc_lower = desc.lower()
        has_strong_desc = any(anchor in desc_lower for anchor in STRONG_3DGS_ANCHORS)
        if not has_strong_desc:
            return True, "no_language_no_license"

    return False, "ok"


def collect_github_radar(
    client: HttpClient,
    cfg: RadarConfig,
    cursors: CursorStore,
    *,
    now: datetime,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    gh_cfg = cfg.sources.get("github", {})
    radar_cfg = gh_cfg.get("radar", {})
    if not gh_cfg.get("enabled", True) or not radar_cfg.get("enabled", True):
        return [], {"status": "disabled", "count": 0}

    api_base = str(gh_cfg.get("api_base", "https://api.github.com")).rstrip("/")
    headers = client.github_headers()
    min_int = max(2.2, float(gh_cfg.get("search_min_interval_sec", 2.2)))
    lookback = int(radar_cfg.get("lookback_days", 7))
    min_stars = int(radar_cfg.get("min_stars", 15))
    per_page = min(50, int(radar_cfg.get("max_results_per_query", 30)))
    created_since = (now - timedelta(days=lookback)).strftime("%Y-%m-%d")

    by_repo_id: dict[int, dict[str, Any]] = {}
    errors: list[str] = []
    incomplete_any = False

    for q_base in radar_cfg.get("queries", []):
        q = f"{q_base} created:>={created_since} stars:>={min_stars}"
        params = urllib.parse.urlencode({"q": q, "sort": "stars", "order": "desc", "per_page": per_page})
        try:
            data, _ = client.get_json(
                f"{api_base}/search/repositories?{params}",
                headers=headers,
                bucket="github_search",
                min_interval_sec=min_int,
            )
            if data.get("incomplete_results"):
                incomplete_any = True
            for repo in data.get("items", []):
                rid = int(repo["id"])
                if rid in by_repo_id:
                    continue
                is_spam, _ = is_spam_github_repo(repo, cfg)
                if is_spam:
                    continue
                full_name = str(repo.get("full_name") or "")
                html_url = str(repo.get("html_url") or f"https://github.com/{full_name}")
                desc = str(repo.get("description") or "")
                topics = [str(t) for t in repo.get("topics", [])]
                matched = matches_recall(f"{full_name} {desc} {' '.join(topics)}", cfg)
                if not matched:
                    continue
                by_repo_id[rid] = {
                    "kind": "repo",
                    "title": f"{full_name}: {desc}" if desc else full_name,
                    "url": html_url,
                    "aliases": [f"github_repo_id:{rid}", f"url:{canonicalize_url(html_url)}"],
                    "source": "github_radar",
                    "repo": full_name,
                    "repo_id": rid,
                    "stars": int(repo.get("stargazers_count") or 0),
                    "license": (repo.get("license") or {}).get("spdx_id"),
                    "published_utc": str(repo.get("created_at") or iso_utc(now)),
                    "snippet": f"Stars: {repo.get('stargazers_count', 0)} | Lang: {repo.get('language') or 'N/A'} | Topics: {', '.join(topics)}\n{desc}",
                    "matched_keywords": matched,
                }
        except Exception as exc:
            errors.append(str(exc))

    items = list(by_repo_id.values())
    status = "degraded" if (errors or incomplete_any) else "ok"
    err_msg = "; ".join(errors + (["incomplete_results=true"] if incomplete_any else [])) or None
    return items, {
        "status": status,
        "error": err_msg,
        "count": len(items),
        "watermark_utc": iso_utc(now) if status == "ok" else None,
    }


def is_npm_prerelease(version: str) -> bool:
    """Return True if a SemVer version string contains a prerelease identifier (e.g. 2.25.0-beta.27)."""
    core = str(version).strip().split("+", 1)[0]
    return "-" in core


def collect_npm(
    client: HttpClient,
    cfg: RadarConfig,
    cursors: CursorStore,
    *,
    now: datetime,
    force_backfill_days: int | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    npm_cfg = cfg.sources.get("npm", {})
    if not npm_cfg.get("enabled", True):
        return [], {"status": "disabled", "count": 0}
    legacy_cursor = cursors.get_source("npm")
    legacy_last_ok = parse_iso_utc(legacy_cursor.get("last_success_utc"))
    cold_days = int(cfg.sources.get("general", {}).get("cold_start_days", 7))
    max_catchup = int(cfg.sources.get("general", {}).get("max_catchup_days", 14))
    skip_prereleases = bool(npm_cfg.get("skip_prereleases", True))

    items: list[dict[str, Any]] = []
    errors: list[str] = []
    degraded_packages: list[str] = []
    per_package: dict[str, Any] = {}

    for pkg_raw in npm_cfg.get("packages", []):
        pkg = str(pkg_raw)
        source_key = f"npm:{pkg.lower()}"
        pkg_cursor = cursors.get_source(source_key)
        last_ok = parse_iso_utc(pkg_cursor.get("last_success_utc")) or legacy_last_ok
        if force_backfill_days is not None:
            since = now - timedelta(days=force_backfill_days)
        elif last_ok is None:
            since = now - timedelta(days=cold_days)
        else:
            since = max(last_ok - timedelta(minutes=15), now - timedelta(days=max_catchup))

        enc = urllib.parse.quote(pkg, safe="")
        pkg_items: list[dict[str, Any]] = []
        try:
            data, _ = client.get_json(f"https://registry.npmjs.org/{enc}", bucket="npm", min_interval_sec=0.3)
            times = data.get("time", {})
            for ver, ts_str in times.items():
                if ver in {"created", "modified"}:
                    continue
                if skip_prereleases and is_npm_prerelease(str(ver)):
                    continue
                pub = parse_iso_utc(str(ts_str))
                if not pub or pub < since:
                    continue
                pkg_url = f"https://www.npmjs.com/package/{pkg}/v/{ver}"
                pkg_items.append(
                    {
                        "kind": "release",
                        "title": f"npm {pkg}@{ver}",
                        "url": pkg_url,
                        "aliases": [f"npm:{pkg}@{ver}", f"url:{canonicalize_url(pkg_url)}"],
                        "source": "npm",
                        "published_utc": iso_utc(pub),
                        "snippet": f"Published npm package {pkg} version {ver} at {iso_utc(pub)}.",
                    }
                )
            items.extend(pkg_items)
            per_package[source_key] = {
                "status": "ok",
                "count": len(pkg_items),
                "watermark_utc": iso_utc(now),
            }
        except Exception as exc:
            degraded_packages.append(pkg)
            errors.append(f"{pkg}: {exc}")
            per_package[source_key] = {
                "status": "degraded",
                "error": str(exc),
                "count": 0,
            }

    return items, {
        "status": "degraded" if errors else "ok",
        "error": "; ".join(errors) if errors else None,
        "count": len(items),
        "watermark_utc": iso_utc(now) if not errors else None,
        "degraded_packages": degraded_packages,
        "per_package": per_package,
    }


def parse_hn_payload(payload: dict[str, Any], cfg: RadarConfig, *, min_points: int) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for hit in payload.get("hits", []):
        points = int(hit.get("points") or 0)
        if points < min_points:
            continue
        oid = str(hit.get("objectID") or "")
        title = str(hit.get("title") or "").strip()
        url = str(hit.get("url") or f"https://news.ycombinator.com/item?id={oid}").strip()
        matched = matches_recall(title, cfg)
        if not matched:
            continue
        aliases = [f"hn:{oid}"]
        arx = extract_arxiv_id(url)
        if arx:
            aliases.append(f"arxiv:{arx[0]}")
        else:
            aliases.append(f"url:{canonicalize_url(url)}")
        items.append(
            {
                "kind": "post",
                "title": title,
                "url": url,
                "aliases": list(dict.fromkeys(aliases)),
                "source": "hn_algolia",
                "published_utc": str(hit.get("created_at") or iso_utc()),
                "points": points,
                "hn_url": f"https://news.ycombinator.com/item?id={oid}",
                "snippet": f"HN discussion ({points} points, {hit.get('num_comments', 0)} comments): {title}",
                "matched_keywords": matched,
            }
        )
    return items


def collect_hn(
    client: HttpClient,
    cfg: RadarConfig,
    cursors: CursorStore,
    *,
    now: datetime,
    force_backfill_days: int | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    hn_cfg = cfg.sources.get("hn", {})
    if not hn_cfg.get("enabled", True):
        return [], {"status": "disabled", "count": 0}
    cursor = cursors.get_source("hn_algolia")
    last_ok = parse_iso_utc(cursor.get("last_success_utc"))
    cold_days = int(cfg.sources.get("general", {}).get("cold_start_days", 7))
    since = now - timedelta(days=force_backfill_days or cold_days) if (force_backfill_days or not last_ok) else last_ok - timedelta(hours=1)
    since_ts = int(since.timestamp())
    min_points = int(hn_cfg.get("min_points", 10))
    api_url = str(hn_cfg.get("api_url", "https://hn.algolia.com/api/v1/search_by_date"))

    by_id: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    for query in hn_cfg.get("queries", []):
        params = urllib.parse.urlencode(
            {
                "query": query,
                "tags": "story",
                "numericFilters": f"created_at_i>{since_ts},points>={min_points}",
                "hitsPerPage": 20,
            }
        )
        try:
            data, _ = client.get_json(f"{api_url}?{params}", bucket="hn", min_interval_sec=0.5)
            for item in parse_hn_payload(data, cfg, min_points=min_points):
                by_id[item["aliases"][0]] = item
        except Exception as exc:
            errors.append(str(exc))

    items = list(by_id.values())
    if errors and not items:
        return [], {"status": "degraded", "error": "; ".join(errors), "count": 0}
    return items, {
        "status": "degraded" if errors else "ok",
        "error": "; ".join(errors) if errors else None,
        "count": len(items),
        "watermark_utc": iso_utc(now) if not errors else None,
    }


def parse_feed_xml(xml_text: str, feed_cfg: dict[str, Any], cfg: RadarConfig, *, since_utc: datetime) -> list[dict[str, Any]]:
    """Parse generic RSS 2.0 or Atom feed."""
    root = ET.fromstring(xml_text)
    feed_name = str(feed_cfg["name"])
    require_filter = bool(feed_cfg.get("require_recall_filter", True))
    items: list[dict[str, Any]] = []

    # RSS 2.0
    rss_nodes = root.findall(".//item")
    if rss_nodes:
        for node in rss_nodes:
            title = re.sub(r"\s+", " ", (node.findtext("title") or "")).strip()
            link = (node.findtext("link") or "").strip()
            desc = strip_html(node.findtext("description") or "")
            pub = parse_rfc2822_or_iso(node.findtext("pubDate"))
            if pub and pub < since_utc:
                continue
            matched = matches_recall(f"{title} {desc}", cfg) if require_filter else ["feed_curated"]
            if require_filter and not matched:
                continue
            if not link:
                continue
            items.append(
                {
                    "kind": "post",
                    "title": title,
                    "url": link,
                    "aliases": [f"url:{canonicalize_url(link)}"],
                    "source": f"rss:{feed_name}",
                    "published_utc": iso_utc(pub) if pub else iso_utc(),
                    "snippet": desc[:1600],
                    "matched_keywords": matched,
                }
            )
        return items

    # Atom
    atom_ns = {"atom": "http://www.w3.org/2005/Atom"}
    for entry in root.findall("atom:entry", atom_ns):
        title = re.sub(r"\s+", " ", (entry.findtext("atom:title", default="", namespaces=atom_ns) or "")).strip()
        link_el = entry.find("atom:link[@rel='alternate']", atom_ns) or entry.find("atom:link", atom_ns)
        link = (link_el.attrib.get("href", "") if link_el is not None else "").strip()
        summary = strip_html(
            entry.findtext("atom:summary", default="", namespaces=atom_ns)
            or entry.findtext("atom:content", default="", namespaces=atom_ns)
            or ""
        )
        pub = parse_rfc2822_or_iso(
            entry.findtext("atom:updated", default="", namespaces=atom_ns)
            or entry.findtext("atom:published", default="", namespaces=atom_ns)
        )
        if pub and pub < since_utc:
            continue
        matched = matches_recall(f"{title} {summary}", cfg) if require_filter else ["feed_curated"]
        if require_filter and not matched:
            continue
        if not link:
            continue
        items.append(
            {
                "kind": "post",
                "title": title,
                "url": link,
                "aliases": [f"url:{canonicalize_url(link)}"],
                "source": f"rss:{feed_name}",
                "published_utc": iso_utc(pub) if pub else iso_utc(),
                "snippet": summary[:1600],
                "matched_keywords": matched,
            }
        )
    return items


def collect_rss_feeds(
    client: HttpClient,
    cfg: RadarConfig,
    cursors: CursorStore,
    *,
    now: datetime,
    force_backfill_days: int | None = None,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    rss_cfg = cfg.sources.get("rss", {})
    if not rss_cfg.get("enabled", True):
        return [], {"status": "disabled", "count": 0}
    cold_days = int(cfg.sources.get("general", {}).get("cold_start_days", 7))
    max_catchup = int(cfg.sources.get("general", {}).get("max_catchup_days", 14))
    all_items: list[dict[str, Any]] = []
    per_feed: dict[str, Any] = {}
    degraded: list[str] = []

    for feed_cfg in rss_cfg.get("feeds", []):
        fname = str(feed_cfg["name"])
        source_key = f"rss:{fname}"
        cursor = cursors.get_source(source_key)
        last_ok = parse_iso_utc(cursor.get("last_success_utc"))
        since = (
            now - timedelta(days=force_backfill_days or cold_days)
            if (force_backfill_days or not last_ok)
            else max(last_ok - timedelta(hours=1), now - timedelta(days=max_catchup))
        )
        try:
            xml_text, _ = client.get_text(str(feed_cfg["url"]), bucket=f"rss:{fname}", min_interval_sec=1.0)
            parsed = parse_feed_xml(xml_text, feed_cfg, cfg, since_utc=since)
            all_items.extend(parsed)
            per_feed[source_key] = {"status": "ok", "count": len(parsed), "watermark_utc": iso_utc(now)}
        except Exception as exc:
            degraded.append(fname)
            per_feed[source_key] = {"status": "degraded", "error": str(exc), "count": 0}

    return all_items, {
        "status": "degraded" if degraded else "ok",
        "count": len(all_items),
        "degraded_feeds": degraded,
        "per_feed": per_feed,
    }


def classify_github_repo_code_status(
    client: HttpClient,
    cfg: RadarConfig,
    repo_full_name: str,
) -> dict[str, Any]:
    """Distinguish placeholder (README-only / coming-soon) vs real released code + license."""
    api_base = str(cfg.sources.get("github", {}).get("api_base", "https://api.github.com")).rstrip("/")
    headers = client.github_headers()
    meta, _ = client.get_json(f"{api_base}/repos/{repo_full_name}", headers=headers, bucket="github", min_interval_sec=0.3)
    repo_id = int(meta["id"])
    license_id = (meta.get("license") or {}).get("spdx_id")
    default_branch = str(meta.get("default_branch") or "main")
    size_kb = int(meta.get("size") or 0)

    tree_data, _ = client.get_json(
        f"{api_base}/repos/{repo_full_name}/git/trees/{default_branch}?recursive=1",
        headers=headers,
        bucket="github",
        min_interval_sec=0.3,
    )
    code_files = 0
    for node in tree_data.get("tree", []):
        if node.get("type") != "blob":
            continue
        p = str(node.get("path") or "").lower()
        for ext in CODE_EXTENSIONS:
            if p.endswith(ext):
                code_files += 1
                break

    readme_hint_placeholder = False
    try:
        readme_meta, _ = client.get_json(
            f"{api_base}/repos/{repo_full_name}/readme", headers=headers, bucket="github", min_interval_sec=0.3
        )
        dl_url = readme_meta.get("download_url")
        if dl_url:
            readme_text, _ = client.get_text(str(dl_url), bucket="github_raw", min_interval_sec=0.2)
            readme_hint_placeholder = bool(PLACEHOLDER_RE.search(readme_text[:4000]))
    except Exception:
        pass

    max_placeholder_files = int(cfg.sources.get("milestones", {}).get("placeholder_max_code_files", 2))
    if code_files > max_placeholder_files and not (code_files <= 3 and readme_hint_placeholder):
        status = "released"
    elif size_kb > 0 or readme_hint_placeholder or code_files <= max_placeholder_files:
        status = "placeholder"
    else:
        status = "none"

    return {
        "repo": repo_full_name,
        "repo_id": repo_id,
        "url": str(meta.get("html_url") or f"https://github.com/{repo_full_name}"),
        "code_status": status,
        "code_files": code_files,
        "license": license_id,
        "stars": int(meta.get("stargazers_count") or 0),
        "pushed_at": meta.get("pushed_at"),
    }


def poll_milestones(
    client: HttpClient,
    cfg: RadarConfig,
    registry: Registry,
    *,
    now: datetime,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Actively poll tracked papers due for delayed code release / v2 / venue milestones."""
    m_cfg = cfg.sources.get("milestones", {})
    if not m_cfg.get("enabled", True):
        return [], {"status": "disabled", "checked": 0, "events": 0}

    intervals = [int(d) for d in m_cfg.get("check_intervals_days", [3, 7, 14, 30, 60, 90])]
    limit = int(m_cfg.get("max_checks_per_run", 15))
    due_items = registry.due_milestone_items(now, limit=limit)
    events: list[dict[str, Any]] = []
    checked_updates: list[dict[str, Any]] = []
    errors: list[str] = []

    for item in due_items:
        item_id = item["id"]
        arxiv_id = item.get("arxiv_id")
        if not arxiv_id:
            for al in item.get("aliases", []):
                if al.startswith("arxiv:"):
                    arxiv_id = al[6:]
                    break
        if not arxiv_id:
            continue

        candidate_repo_url = item.get("code_url")
        venue_detected: str | None = None
        new_version: int | None = None

        # Signal 1: HF paper endpoint githubRepo
        if not candidate_repo_url:
            try:
                hf_data, _ = client.get_json(
                    f"https://huggingface.co/api/papers/{arxiv_id}", bucket="hf", min_interval_sec=0.8
                )
                gh = str(hf_data.get("githubRepo") or "").strip()
                if gh:
                    candidate_repo_url = gh
            except Exception:
                pass

        # Signal 2: arXiv API single-paper metadata (comments, journal_ref, version)
        try:
            api_url = str(cfg.sources.get("arxiv", {}).get("api_url", "https://export.arxiv.org/api/query"))
            xml_text, _ = client.get_text(
                f"{api_url}?id_list={urllib.parse.quote(arxiv_id)}", bucket="arxiv", min_interval_sec=3.1
            )
            root = ET.fromstring(xml_text)
            entry = root.find("atom:entry", ARXIV_NS)
            if entry is not None:
                raw_id = entry.findtext("atom:id", default="", namespaces=ARXIV_NS) or ""
                arx = extract_arxiv_id(raw_id)
                if arx and arx[1] and arx[1] > int(item.get("arxiv_version") or 1):
                    new_version = arx[1]
                comment = (entry.findtext("arxiv:comment", default="", namespaces=ARXIV_NS) or "").strip()
                jref = (entry.findtext("arxiv:journal_ref", default="", namespaces=ARXIV_NS) or "").strip()
                if jref and jref != item.get("venue"):
                    venue_detected = jref
                if not candidate_repo_url:
                    gh_found = extract_github_urls_from_text(f"{comment} {entry.findtext('atom:summary', default='', namespaces=ARXIV_NS) or ''}")
                    if gh_found:
                        candidate_repo_url = gh_found[0]
        except Exception as exc:
            errors.append(f"{arxiv_id} arxiv_check: {exc}")

        # Signal 3: GitHub README search by arXiv base ID
        if not candidate_repo_url:
            try:
                api_base = str(cfg.sources.get("github", {}).get("api_base", "https://api.github.com")).rstrip("/")
                q = urllib.parse.urlencode({"q": f'"{arxiv_id}" in:readme', "sort": "stars", "order": "desc", "per_page": 3})
                data, _ = client.get_json(
                    f"{api_base}/search/repositories?{q}",
                    headers=client.github_headers(),
                    bucket="github_search",
                    min_interval_sec=2.2,
                )
                hits = data.get("items", [])
                if hits:
                    candidate_repo_url = str(hits[0].get("html_url") or "")
            except Exception as exc:
                errors.append(f"{arxiv_id} gh_search: {exc}")

        # Inspect repo if found to separate placeholder vs released
        next_check = compute_next_check_at(item.get("first_seen") or iso_utc(now), intervals, now=now)
        if candidate_repo_url:
            repo_slug = extract_github_repo(candidate_repo_url)
            if repo_slug:
                try:
                    repo_info = classify_github_repo_code_status(client, cfg, repo_slug)
                    prev_status = item.get("code_status") or "none"
                    new_status = repo_info["code_status"]
                    if new_status == "released" and prev_status != "released":
                        ev_id = f"milestone:{item_id}:code_released:{repo_info['repo_id']}"
                        if ev_id not in registry.event_ids:
                            events.append(
                                {
                                    "kind": "milestone",
                                    "milestone_type": "code_released",
                                    "milestone_target_id": item_id,
                                    "event_id": ev_id,
                                    "title": f"[Code Released] {item.get('title', '')}",
                                    "url": repo_info["url"],
                                    "aliases": [f"github_repo_id:{repo_info['repo_id']}"],
                                    "source": "milestone_poller",
                                    "published_utc": iso_utc(now),
                                    "code_status": "released",
                                    "code_url": repo_info["url"],
                                    "license": repo_info["license"],
                                    "snippet": (
                                        f"Tracked paper {item_id} ({arxiv_id}) now has substantive code at "
                                        f"{repo_info['url']} ({repo_info['code_files']} code files, "
                                        f"license={repo_info['license'] or 'unknown'}, stars={repo_info['stars']})."
                                    ),
                                }
                            )
                        next_check = None
                    else:
                        checked_updates.append(
                            {
                                "item_id": item_id,
                                "code_status": new_status,
                                "code_url": repo_info["url"],
                                "code_checked_at": iso_utc(now),
                                "next_code_check_at": next_check,
                            }
                        )
                except Exception as exc:
                    errors.append(f"{arxiv_id} repo_inspect: {exc}")
                    checked_updates.append(
                        {"item_id": item_id, "code_checked_at": iso_utc(now), "next_code_check_at": next_check}
                    )
        else:
            checked_updates.append(
                {"item_id": item_id, "code_checked_at": iso_utc(now), "next_code_check_at": next_check}
            )

        if venue_detected:
            ev_id = f"milestone:{item_id}:venue:{sha256_text(venue_detected)[:10]}"
            if ev_id not in registry.event_ids:
                events.append(
                    {
                        "kind": "milestone",
                        "milestone_type": "venue_accepted",
                        "milestone_target_id": item_id,
                        "event_id": ev_id,
                        "title": f"[Venue Update] {item.get('title', '')}",
                        "url": item.get("url") or f"https://arxiv.org/abs/{arxiv_id}",
                        "aliases": [],
                        "source": "milestone_poller",
                        "published_utc": iso_utc(now),
                        "venue": venue_detected,
                        "snippet": f"arXiv journal_ref updated to: {venue_detected}",
                    }
                )
        if new_version:
            ev_id = f"milestone:{item_id}:arxiv_v{new_version}"
            if ev_id not in registry.event_ids:
                events.append(
                    {
                        "kind": "milestone",
                        "milestone_type": "arxiv_revision",
                        "milestone_target_id": item_id,
                        "event_id": ev_id,
                        "title": f"[arXiv v{new_version}] {item.get('title', '')}",
                        "url": f"https://arxiv.org/abs/{arxiv_id}v{new_version}",
                        "aliases": [],
                        "source": "milestone_poller",
                        "published_utc": iso_utc(now),
                        "arxiv_version": new_version,
                        "snippet": f"New arXiv revision v{new_version} detected for {arxiv_id}; inspect for substantive changes.",
                    }
                )

    return events, {
        "status": "degraded" if errors else "ok",
        "checked": len(due_items),
        "events": len(events),
        "checked_updates": checked_updates,
        "errors": errors,
    }
