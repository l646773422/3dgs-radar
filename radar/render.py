from __future__ import annotations

import os
import re
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from radar.config import RadarConfig
from radar.registry import Registry
from radar.utils import iso_week_label, write_if_changed

README_START = "<!-- RADAR:LATEST:START -->"
README_END = "<!-- RADAR:LATEST:END -->"


def _yaml_scalar(val: Any) -> str:
    if val is None:
        return "null"
    if isinstance(val, bool):
        return "true" if val else "false"
    if isinstance(val, (int, float)):
        return str(val)
    text = str(val).replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
    return f'"{text}"'


def _yaml_list(items: list[Any]) -> str:
    if not items:
        return "[]"
    return "[" + ", ".join(_yaml_scalar(x) for x in items) + "]"


def rel_link(from_path: str, to_path: str) -> str:
    from_dir = os.path.dirname(from_path.replace("\\", "/")) or "."
    rel = os.path.relpath(to_path.replace("\\", "/"), start=from_dir)
    return rel.replace("\\", "/")


def render_item_card(item: dict[str, Any]) -> str:
    """Deterministically render a permanent item Markdown card."""
    sources_compact = [
        f"{s.get('source', 'unknown')}@{s.get('seen_at', '')[:10]}" for s in item.get("sources", [])
    ]
    fm_lines = [
        "---",
        f"schema_version: {item.get('schema_version', 1)}",
        f"id: {_yaml_scalar(item['id'])}",
        f"title: {_yaml_scalar(item.get('title', ''))}",
        f"kind: {_yaml_scalar(item.get('kind', 'paper'))}",
        f"status: {_yaml_scalar(item.get('status', 'skipped'))}",
        f"status_reason: {_yaml_scalar(item.get('status_reason', 'out_of_scope'))}",
        f"read_depth: {_yaml_scalar(item.get('read_depth', 'abstract'))}",
        f"relevance_score: {item.get('relevance_score', 0)}",
        f"target_projects: {_yaml_list(item.get('target_projects', []))}",
        f"tags: {_yaml_list(item.get('tags', []))}",
        f"url: {_yaml_scalar(item.get('url', ''))}",
        f"code_status: {_yaml_scalar(item.get('code_status', 'none'))}",
        f"code_url: {_yaml_scalar(item.get('code_url'))}",
        f"license: {_yaml_scalar(item.get('license'))}",
        f"venue: {_yaml_scalar(item.get('venue'))}",
        f"arxiv_id: {_yaml_scalar(item.get('arxiv_id'))}",
        f"arxiv_version: {_yaml_scalar(item.get('arxiv_version'))}",
        f"aliases: {_yaml_list(item.get('aliases', []))}",
        f"related_ids: {_yaml_list(item.get('related_ids', []))}",
        f"sources: {_yaml_list(sources_compact)}",
        f"first_seen: {_yaml_scalar(item.get('first_seen'))}",
        f"last_seen: {_yaml_scalar(item.get('last_seen'))}",
        f"generated_by: {_yaml_scalar(item.get('generated_by', 'radar-deterministic'))}",
        f"human_reviewed: {_yaml_scalar(bool(item.get('human_reviewed', False)))}",
        "---",
        "",
        f"# {item.get('title', item['id'])}",
        "",
        f"- **ID**: `{item['id']}` | **Kind**: `{item.get('kind')}` | **Status**: `{item.get('status')}` (`{item.get('status_reason')}`)",
        f"- **Link**: {item.get('url', '')}",
    ]
    if item.get("code_url"):
        fm_lines.append(
            f"- **Code**: {item['code_url']} (`{item.get('code_status', 'none')}`, license: `{item.get('license') or 'unknown'}`)"
        )
    elif item.get("kind") == "paper":
        fm_lines.append(f"- **Code**: `{item.get('code_status', 'none')}`")
    if item.get("venue"):
        fm_lines.append(f"- **Venue**: {item['venue']}")

    # Skipped cards: ZERO LLM prose, neutral standardized statement only
    if item.get("status") == "skipped":
        fm_lines.extend(
            [
                "",
                "## Triage Note",
                "",
                "This item was recorded in the archive for auditability and deduplication, and marked `out_of_scope` relative to the current focus of `4DGS-Spatial-Platform` and `3d-pipeline`. This classification reflects scope alignment only, not technical quality.",
                "",
            ]
        )
        matched = item.get("matched_keywords") or []
        if matched:
            fm_lines.append(f"- **Recall Keywords**: {', '.join(f'`{k}`' for k in matched)}")
            fm_lines.append("")
    else:
        if item.get("one_liner"):
            fm_lines.extend(["", "## One-Liner", "", str(item["one_liner"]).strip(), ""])
        if item.get("summary"):
            fm_lines.extend(["## Summary", "", str(item["summary"]).strip(), ""])

        proj_notes = item.get("project_notes") or {}
        if proj_notes:
            fm_lines.extend(["## Project Applicability", ""])
            for proj_key in sorted(proj_notes):
                fm_lines.append(f"- **{proj_key}**: {proj_notes[proj_key]}")
            fm_lines.append("")

        evidence = item.get("evidence") or []
        fm_lines.extend(
            [
                "## Verification & Evidence",
                "",
                f"- **Read Depth**: `{item.get('read_depth', 'abstract')}`",
            ]
        )
        for ev in evidence:
            fm_lines.append(f"- {ev}")
        fm_lines.append("")

    updates = item.get("updates") or []
    if updates:
        fm_lines.extend(["## Updates", ""])
        for upd in updates:
            date_str = str(upd.get("date") or upd.get("ts", ""))[:10]
            utype = upd.get("type", "update")
            note = upd.get("note", "")
            u_url = upd.get("url")
            suffix = f" ([link]({u_url}))" if u_url else ""
            fm_lines.append(f"- **{date_str} [{utype}]**: {note}{suffix}")
        fm_lines.append("")

    return "\n".join(fm_lines).rstrip() + "\n"


def render_daily_digest(
    *,
    biz_date: str,
    run_id: str,
    executive_note: str,
    must_reads: list[dict[str, Any]],
    milestones: list[tuple[dict[str, Any], dict[str, Any]]],
    watchlist: list[dict[str, Any]],
    ecosystem: list[dict[str, Any]],
    skipped: list[dict[str, Any]],
    silent_merges: int,
    source_health: dict[str, Any],
    last_run_gap_days: int | None,
) -> str:
    digest_path = f"digests/{biz_date}.md"
    degraded = [name for name, info in sorted(source_health.items()) if isinstance(info, dict) and info.get("status") == "degraded"]

    lines = [
        f"# 3DGS Radar Daily Digest — {biz_date}",
        "",
        f"> Run `{run_id}` · Auto-generated (`human_reviewed: false`)"
        + (f" · Gap since last run: **{last_run_gap_days}d**" if last_run_gap_days and last_run_gap_days > 1 else ""),
        "",
    ]
    if degraded:
        lines.extend(
            [
                f"> **Degraded Sources** (watermarks preserved for next recovery): {', '.join(f'`{s}`' for s in degraded)}",
                "",
            ]
        )
    if executive_note.strip():
        lines.extend([executive_note.strip(), ""])

    # 1. Must-read
    lines.extend(["## 🔥 今日必读 (Must-Read)", ""])
    if not must_reads:
        lines.append("_今日无达到必读阈值的条目（不凑数）。_")
        lines.append("")
    else:
        for item in sorted(must_reads, key=lambda x: (-float(x.get("relevance_score", 0)), x["id"])):
            proj_badges = " ".join(f"`{p}`" for p in item.get("target_projects", [])) or "`general`"
            tag_badges = " ".join(f"`{t}`" for t in item.get("tags", [])[:3])
            link = rel_link(digest_path, item["card_path"])
            code_badge = f"`code:{item.get('code_status', 'none')}`"
            if item.get("license"):
                code_badge += f" `{item['license']}`"
            lines.append(f"### [{item['title']}]({link})")
            lines.append(
                f"- **归属**: {proj_badges} | **标签**: {tag_badges} | **评分**: `{item.get('relevance_score')}` | **深度**: `{item.get('read_depth')}` | {code_badge}"
            )
            if item.get("one_liner"):
                lines.append(f"- **核心**: {item['one_liner']}")
            lines.append(f"- **原址**: {item.get('url', '')}" + (f" · **代码**: {item['code_url']}" if item.get("code_url") else ""))
            lines.append("")

    # 2. Milestone updates
    lines.extend(["## 📌 既往追踪 · 重要更新", ""])
    if not milestones:
        lines.append("_今日无既往条目的里程碑更新。_")
        lines.append("")
    else:
        for item, upd in milestones:
            link = rel_link(digest_path, item["card_path"])
            lines.append(
                f"- **[{upd.get('type', 'update')}]** [{item['title']}]({link}) — {upd.get('note', '')}"
            )
        lines.append("")

    # 3. Watchlist
    lines.extend(["## 👀 值得关注 (Watchlist)", ""])
    if not watchlist:
        lines.append("_今日无新增关注条目。_")
        lines.append("")
    else:
        for item in sorted(watchlist, key=lambda x: (-float(x.get("relevance_score", 0)), x["id"])):
            link = rel_link(digest_path, item["card_path"])
            projs = ", ".join(item.get("target_projects", [])) or "general"
            one = item.get("one_liner") or ""
            lines.append(f"- [{item['title']}]({link}) (`{projs}`, `{item.get('read_depth')}`) — {one}")
        lines.append("")

    # 4. Ecosystem releases & PRs
    lines.extend(["## 🛠️ 重点仓与生态动态", ""])
    if not ecosystem:
        lines.append("_今日无重点仓库发版或重要 PR。_")
        lines.append("")
    else:
        for item in sorted(ecosystem, key=lambda x: x["id"]):
            link = rel_link(digest_path, item["card_path"])
            one = item.get("one_liner") or ""
            lines.append(f"- `[{item.get('kind')}]` [{item['title']}]({link})" + (f" — {one}" if one else ""))
        lines.append("")

    # 5. Funnel & skipped fold
    total_cards = len(must_reads) + len(watchlist) + len(ecosystem) + len(skipped)
    lines.extend(
        [
            "<details>",
            f"<summary>📊 今日扫描漏斗（新增卡片 {total_cards} · 必读 {len(must_reads)} · 里程碑 {len(milestones)} · 关注 {len(watchlist)} · 生态 {len(ecosystem)} · 略过 {len(skipped)} · 静默合并 {silent_merges}）</summary>",
            "",
            "### 信源状态",
            "",
            "| Source | Status | Count | Note |",
            "|---|---|---|---|",
        ]
    )
    for sname, info in sorted(source_health.items()):
        if not isinstance(info, dict):
            continue
        lines.append(
            f"| `{sname}` | `{info.get('status', 'ok')}` | {info.get('count', 0)} | {str(info.get('error') or '')[:100]} |"
        )
    lines.append("")

    if skipped:
        lines.extend(["### 已归档但不在当前范围 (`out_of_scope`)", ""])
        for item in sorted(skipped, key=lambda x: x["id"]):
            link = rel_link(digest_path, item["card_path"])
            lines.append(f"- [{item['title']}]({link}) (`{item.get('kind')}`)")
        lines.append("")
    lines.extend(["</details>", ""])
    return "\n".join(lines).rstrip() + "\n"


def render_weekly_rollup(
    *,
    biz_date: str,
    registry: Registry,
) -> tuple[str, str]:
    """Deterministically compile a 7-day weekly rollup from registry items."""
    week_label = iso_week_label(biz_date)
    weekly_path = f"weekly/{week_label}.md"
    end_dt = datetime.strptime(biz_date, "%Y-%m-%d")
    start_dt = end_dt - timedelta(days=6)
    start_str = start_dt.strftime("%Y-%m-%d")

    week_items = [
        item
        for item in registry.items.values()
        if start_str <= str(item.get("first_seen_date") or "") <= biz_date
    ]
    must_reads = [i for i in week_items if i.get("status") == "must-read"]
    must_reads.sort(key=lambda x: (-float(x.get("relevance_score", 0)), x["id"]))
    eco = [i for i in week_items if i.get("kind") in {"release", "pr"} and i.get("status") != "skipped"]
    milestones: list[tuple[dict[str, Any], dict[str, Any]]] = []
    for item in registry.items.values():
        for upd in item.get("updates", []):
            udate = str(upd.get("date") or upd.get("ts", ""))[:10]
            if start_str <= udate <= biz_date:
                milestones.append((item, upd))

    topic_counts: dict[str, int] = defaultdict(int)
    for item in week_items:
        if item.get("status") == "skipped":
            continue
        for tag in item.get("tags", []):
            topic_counts[tag] += 1

    lines = [
        f"# 3DGS Radar Weekly Rollup — {week_label} ({start_str} ~ {biz_date})",
        "",
        f"> 过去 7 天共新增档案 **{len(week_items)}** 篇，其中必读 **{len(must_reads)}** 篇、里程碑更新 **{len(milestones)}** 条、生态发版/PR **{len(eco)}** 条。",
        "",
        "## 🏆 本周 Top 精选",
        "",
    ]
    if not must_reads:
        lines.append("_本周无达到必读阈值的条目。_")
        lines.append("")
    else:
        for item in must_reads[:10]:
            link = rel_link(weekly_path, item["card_path"])
            projs = ", ".join(item.get("target_projects", [])) or "general"
            lines.append(
                f"- [{item['title']}]({link}) (`{projs}`, 评分 `{item.get('relevance_score')}`, `code:{item.get('code_status')}`) — {item.get('one_liner', '')}"
            )
        lines.append("")

    lines.extend(["## 📌 本周里程碑进展", ""])
    if not milestones:
        lines.append("_本周无既往追踪条目的里程碑更新。_")
        lines.append("")
    else:
        for item, upd in milestones:
            link = rel_link(weekly_path, item["card_path"])
            lines.append(f"- **{str(upd.get('date', ''))[:10]} [{upd.get('type')}]** [{item['title']}]({link}) — {upd.get('note', '')}")
        lines.append("")

    lines.extend(["## 🛠️ 本周重点仓库发版与 PR", ""])
    if not eco:
        lines.append("_本周无重点仓库发版或关键 PR。_")
        lines.append("")
    else:
        for item in sorted(eco, key=lambda x: x["id"]):
            link = rel_link(weekly_path, item["card_path"])
            lines.append(f"- [{item['title']}]({link}) — {item.get('one_liner', '')}")
        lines.append("")

    if topic_counts:
        lines.extend(["## 📈 本周专题分布", "", "| Topic | Count |", "|---|---|"])
        for tag, cnt in sorted(topic_counts.items(), key=lambda kv: (-kv[1], kv[0])):
            lines.append(f"| `{tag}` | {cnt} |")
        lines.append("")

    return weekly_path, "\n".join(lines).rstrip() + "\n"


def render_indexes(repo_root: Path, registry: Registry, cfg: RadarConfig) -> list[str]:
    """Regenerate deterministic read-only indexes; only write files that changed."""
    changed: list[str] = []
    idx_dir = repo_root / "indexes"
    idx_dir.mkdir(parents=True, exist_ok=True)

    active = [i for i in registry.items.values() if i.get("status") != "skipped"]
    must_reads = sorted(
        [i for i in active if i.get("status") == "must-read"],
        key=lambda x: (str(x.get("first_seen_date") or ""), float(x.get("relevance_score", 0)), x["id"]),
        reverse=True,
    )

    # 1. must-read.md
    mr_lines = ["# Must-Read Index", "", "| Date | Title | Projects | Code | Depth | Score |", "|---|---|---|---|---|---|"]
    for item in must_reads:
        link = rel_link("indexes/must-read.md", item["card_path"])
        projs = ", ".join(item.get("target_projects", []))
        mr_lines.append(
            f"| {item.get('first_seen_date', '')} | [{item['title']}]({link}) | `{projs}` | `{item.get('code_status', 'none')}` | `{item.get('read_depth', 'abstract')}` | {item.get('relevance_score', 0)} |"
        )
    if write_if_changed(idx_dir / "must-read.md", "\n".join(mr_lines) + "\n"):
        changed.append("indexes/must-read.md")

    # 2. by-project.md
    bp_lines = ["# Index by Project", ""]
    for proj_key in sorted(cfg.projects.get("projects", {}).keys()):
        pinfo = cfg.projects["projects"][proj_key]
        bp_lines.extend([f"## {pinfo.get('display_name', proj_key)} (`{proj_key}`)", ""])
        p_items = sorted(
            [i for i in active if proj_key in i.get("target_projects", [])],
            key=lambda x: (str(x.get("first_seen_date") or ""), float(x.get("relevance_score", 0)), x["id"]),
            reverse=True,
        )
        if not p_items:
            bp_lines.append("_No items yet._")
        else:
            for item in p_items[:200]:
                link = rel_link("indexes/by-project.md", item["card_path"])
                bp_lines.append(
                    f"- **{item.get('first_seen_date', '')}** `[{item.get('status')}]` [{item['title']}]({link})"
                )
        bp_lines.append("")
    if write_if_changed(idx_dir / "by-project.md", "\n".join(bp_lines).rstrip() + "\n"):
        changed.append("indexes/by-project.md")

    # 3. by-topic.md
    bt_lines = ["# Index by Topic", ""]
    allowed_tags = cfg.taxonomy.get("taxonomy", {}).get("allowed_tags", [])
    for tag in allowed_tags:
        t_items = sorted(
            [i for i in active if tag in i.get("tags", [])],
            key=lambda x: (str(x.get("first_seen_date") or ""), x["id"]),
            reverse=True,
        )
        if not t_items:
            continue
        bt_lines.extend([f"## `{tag}` ({len(t_items)})", ""])
        for item in t_items[:150]:
            link = rel_link("indexes/by-topic.md", item["card_path"])
            bt_lines.append(f"- **{item.get('first_seen_date', '')}** `[{item.get('status')}]` [{item['title']}]({link})")
        bt_lines.append("")
    if len(bt_lines) == 2:
        bt_lines.append("_No categorized items yet._\n")
    if write_if_changed(idx_dir / "by-topic.md", "\n".join(bt_lines).rstrip() + "\n"):
        changed.append("indexes/by-topic.md")

    return changed


def update_readme_latest(repo_root: Path, *, latest_digest: str | None, latest_weekly: str | None) -> bool:
    readme = repo_root / "README.md"
    if not readme.exists():
        return False
    text = readme.read_text(encoding="utf-8")
    if README_START not in text or README_END not in text:
        return False
    digest_md = f"[{Path(latest_digest).stem}]({latest_digest})" if latest_digest else "_Not generated yet_"
    weekly_md = f"[{Path(latest_weekly).stem}]({latest_weekly})" if latest_weekly else "_Not generated yet_"
    block = "\n".join(
        [
            README_START,
            "## Latest Reports",
            f"- Daily Digest: {digest_md}",
            f"- Weekly Rollup: {weekly_md}",
            "- Indexes: [Must-Read](indexes/must-read.md) · [By Project](indexes/by-project.md) · [By Topic](indexes/by-topic.md)",
            README_END,
        ]
    )
    updated = re.sub(
        re.escape(README_START) + r".*?" + re.escape(README_END),
        block,
        text,
        flags=re.DOTALL,
    )
    return write_if_changed(readme, updated)
