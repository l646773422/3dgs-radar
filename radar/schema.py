from __future__ import annotations

import re
from typing import Any

from radar.config import RadarConfig
from radar.registry import Registry

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

ALLOWED_TOP_KEYS = frozenset(
    {
        "schema_version",
        "run_id",
        "business_date",
        "candidates_sha256",
        "generated_by",
        "executive_note",
        "decisions",
    }
)
ALLOWED_DECISION_KEYS = frozenset(
    {
        "candidate_id",
        "action",
        "merge_into",
        "merge_reason",
        "status",
        "status_reason",
        "read_depth",
        "tags",
        "target_projects",
        "relevance_score",
        "one_liner",
        "summary",
        "project_notes",
        "code_status",
        "code_url",
        "license",
        "venue",
        "evidence",
        "related_ids",
        "milestone_note",
    }
)


class DecisionValidationError(ValueError):
    """Raised when decisions.json violates schema, coverage, or anti-hallucination rules."""


def validate_decisions(
    decisions_doc: dict[str, Any],
    candidates_doc: dict[str, Any],
    cfg: RadarConfig,
    registry: Registry,
    *,
    hydrated_manifest: dict[str, Any] | None = None,
) -> list[str]:
    """Validate decisions.json strictly. Returns list of errors (empty means valid)."""
    errors: list[str] = []
    if not isinstance(decisions_doc, dict):
        return ["decisions.json root must be a JSON object"]

    extra_top = set(decisions_doc.keys()) - ALLOWED_TOP_KEYS
    if extra_top:
        errors.append(f"Unexpected top-level keys: {sorted(extra_top)}")

    if decisions_doc.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if decisions_doc.get("run_id") != candidates_doc.get("run_id"):
        errors.append(
            f"run_id mismatch: decisions={decisions_doc.get('run_id')!r} vs candidates={candidates_doc.get('run_id')!r}"
        )
    biz_date = str(decisions_doc.get("business_date") or "")
    if not DATE_RE.match(biz_date) or biz_date != candidates_doc.get("business_date"):
        errors.append(
            f"business_date mismatch: decisions={biz_date!r} vs candidates={candidates_doc.get('business_date')!r}"
        )
    csha = str(decisions_doc.get("candidates_sha256") or "")
    if not SHA256_RE.match(csha) or csha != candidates_doc.get("candidates_sha256"):
        errors.append("candidates_sha256 does not match frozen candidates.json hash")
    if not isinstance(decisions_doc.get("generated_by"), str) or not decisions_doc["generated_by"].strip():
        errors.append("generated_by must be a non-empty string")

    decisions = decisions_doc.get("decisions")
    if not isinstance(decisions, list):
        return errors + ["decisions must be an array"]

    tax = cfg.taxonomy.get("taxonomy", {})
    allowed_tags = set(tax.get("allowed_tags", []))
    allowed_statuses = set(tax.get("allowed_statuses", []))
    allowed_reasons = set(tax.get("allowed_status_reasons", []))
    allowed_depths = set(tax.get("allowed_read_depths", []))
    allowed_code = set(tax.get("allowed_code_statuses", []))
    allowed_projects = set(cfg.projects.get("projects", {}).keys())
    scoring = cfg.projects.get("scoring", {})
    must_threshold = float(scoring.get("must_read_threshold", 4.0))
    max_must = int(scoring.get("max_must_read_per_day", 5))

    expected_cids = [c["candidate_id"] for c in candidates_doc.get("candidates", [])]
    expected_map = {c["candidate_id"]: c for c in candidates_doc.get("candidates", [])}
    seen_cids: set[str] = set()
    must_read_count = 0

    for idx, dec in enumerate(decisions):
        prefix = f"decisions[{idx}]"
        if not isinstance(dec, dict):
            errors.append(f"{prefix}: must be an object")
            continue
        extra_keys = set(dec.keys()) - ALLOWED_DECISION_KEYS
        if extra_keys:
            errors.append(f"{prefix}: unexpected keys {sorted(extra_keys)}")

        cid = dec.get("candidate_id")
        if not isinstance(cid, str) or cid not in expected_map:
            errors.append(f"{prefix}: unknown candidate_id {cid!r}")
            continue
        if cid in seen_cids:
            errors.append(f"{prefix}: duplicate decision for candidate_id {cid!r}")
            continue
        seen_cids.add(cid)

        cand = expected_map[cid]
        action = dec.get("action")
        if action not in {"create", "merge", "milestone_update"}:
            errors.append(f"{prefix} ({cid}): invalid action {action!r}")

        merge_into = dec.get("merge_into")
        if action in {"merge", "milestone_update"}:
            if not isinstance(merge_into, str) or merge_into not in registry.items:
                errors.append(f"{prefix} ({cid}): action={action} requires existing merge_into item_id")
        elif merge_into not in (None, ""):
            errors.append(f"{prefix} ({cid}): action=create must have merge_into=null")

        if cand.get("kind") == "milestone" and action != "milestone_update":
            errors.append(f"{prefix} ({cid}): milestone candidate must use action='milestone_update'")

        status = dec.get("status")
        if status not in allowed_statuses:
            errors.append(f"{prefix} ({cid}): invalid status {status!r}")

        status_reason = dec.get("status_reason")
        if status_reason not in allowed_reasons:
            errors.append(f"{prefix} ({cid}): invalid status_reason {status_reason!r}")

        read_depth = dec.get("read_depth")
        if read_depth not in allowed_depths:
            errors.append(f"{prefix} ({cid}): invalid read_depth {read_depth!r}")

        tags = dec.get("tags")
        if not isinstance(tags, list) or len(tags) > 6:
            errors.append(f"{prefix} ({cid}): tags must be an array of at most 6 strings")
        else:
            bad_tags = [t for t in tags if t not in allowed_tags]
            if bad_tags:
                errors.append(f"{prefix} ({cid}): uncontrolled tags {bad_tags}")

        target_projects = dec.get("target_projects")
        if not isinstance(target_projects, list):
            errors.append(f"{prefix} ({cid}): target_projects must be an array")
        else:
            bad_proj = [p for p in target_projects if p not in allowed_projects]
            if bad_proj:
                errors.append(f"{prefix} ({cid}): unknown target_projects {bad_proj}")

        score = dec.get("relevance_score")
        if not isinstance(score, (int, float)) or score < 0 or score > 5:
            errors.append(f"{prefix} ({cid}): relevance_score must be a number in [0, 5]")
        else:
            if status == "must-read":
                must_read_count += 1
                if float(score) < must_threshold:
                    errors.append(
                        f"{prefix} ({cid}): must-read requires relevance_score >= {must_threshold} (got {score})"
                    )

        code_status = dec.get("code_status")
        if code_status is not None and code_status not in allowed_code:
            errors.append(f"{prefix} ({cid}): invalid code_status {code_status!r}")

        evidence = dec.get("evidence") or []
        if not isinstance(evidence, list):
            errors.append(f"{prefix} ({cid}): evidence must be an array")
        elif read_depth == "deep":
            if not evidence:
                errors.append(f"{prefix} ({cid}): read_depth='deep' requires non-empty evidence[]")
            if hydrated_manifest is not None:
                h_info = hydrated_manifest.get("items", {}).get(cid)
                if not h_info or h_info.get("hydrated_depth") != "deep":
                    errors.append(
                        f"{prefix} ({cid}): read_depth='deep' claimed without deep hydration record in manifest"
                    )

        one_liner = str(dec.get("one_liner") or "").strip()
        summary = str(dec.get("summary") or "").strip()
        if status == "skipped":
            if one_liner or summary:
                errors.append(f"{prefix} ({cid}): skipped items must have empty one_liner and summary (zero LLM prose)")
        elif status == "must-read" and action == "create":
            if not one_liner or not summary:
                errors.append(f"{prefix} ({cid}): must-read items require non-empty one_liner and summary")

    missing_cids = [cid for cid in expected_cids if cid not in seen_cids]
    if missing_cids:
        errors.append(f"Missing decisions for candidates: {missing_cids[:10]}")

    if must_read_count > max_must:
        errors.append(f"Too many must-read items ({must_read_count} > max {max_must})")

    return errors
