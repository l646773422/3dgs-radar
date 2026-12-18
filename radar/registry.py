from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any

from radar.utils import (
    atomic_write_json,
    atomic_write_text,
    iso_utc,
    parse_iso_utc,
    safe_slug,
    title_similarity,
    utc_now,
)


class RegistryIntegrityError(RuntimeError):
    """Raised on corrupt registry lines or hard alias collision."""


@dataclass
class Registry:
    path: Path
    items: dict[str, dict[str, Any]] = field(default_factory=dict)
    alias_to_id: dict[str, str] = field(default_factory=dict)
    event_ids: set[str] = field(default_factory=set)
    warnings: list[str] = field(default_factory=list)
    _pending_ops: list[dict[str, Any]] = field(default_factory=list)

    @classmethod
    def load(cls, path: Path, *, allow_corrupt_tail: bool = True) -> "Registry":
        reg = cls(path=path)
        if not path.exists():
            return reg
        raw_lines = path.read_text(encoding="utf-8").splitlines()
        for idx, line in enumerate(raw_lines, start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                rec = json.loads(stripped)
            except json.JSONDecodeError as exc:
                is_last = idx == len(raw_lines)
                if is_last and allow_corrupt_tail:
                    reg.warnings.append(f"Skipped truncated trailing JSONL line {idx}: {exc}")
                    continue
                raise RegistryIntegrityError(f"Corrupt JSONL line {idx} in {path}: {exc}") from exc
            reg._fold_event(rec, line_no=idx)
        return reg

    def _fold_event(self, rec: dict[str, Any], *, line_no: int = 0) -> None:
        op = rec.get("op")
        item_id = rec.get("id")
        if not item_id or not isinstance(item_id, str):
            raise RegistryIntegrityError(f"Missing string id at line {line_no}")

        if op == "create":
            item = dict(rec["item"])
            item["id"] = item_id
            if item_id in self.items:
                raise RegistryIntegrityError(f"Duplicate create for id={item_id} at line {line_no}")
            self._register_aliases(item_id, item.get("aliases", []), strict=True)
            for upd in item.get("updates", []):
                if upd.get("event_id"):
                    self.event_ids.add(upd["event_id"])
            self.items[item_id] = item
        elif op == "upsert":
            if item_id not in self.items:
                raise RegistryIntegrityError(f"Upsert for unknown id={item_id} at line {line_no}")
            patch = rec.get("patch", {})
            item = self.items[item_id]
            new_aliases = patch.get("add_aliases", [])
            if new_aliases:
                self._register_aliases(item_id, new_aliases, strict=True)
                merged_aliases = list(dict.fromkeys([*item.get("aliases", []), *new_aliases]))
                item["aliases"] = merged_aliases
            new_sources = patch.get("add_sources", [])
            if new_sources:
                existing_keys = {
                    (s.get("source"), s.get("url"), s.get("seen_at")) for s in item.get("sources", [])
                }
                for src in new_sources:
                    k = (src.get("source"), src.get("url"), src.get("seen_at"))
                    if k not in existing_keys:
                        item.setdefault("sources", []).append(src)
                        existing_keys.add(k)
            new_updates = patch.get("add_updates", [])
            if new_updates:
                for upd in new_updates:
                    ev_id = upd.get("event_id")
                    if ev_id and ev_id in self.event_ids:
                        continue
                    item.setdefault("updates", []).append(upd)
                    if ev_id:
                        self.event_ids.add(ev_id)
            for key, val in patch.get("set_fields", {}).items():
                # Guard immutable fields
                if key in {"id", "card_path", "first_seen", "first_seen_date"}:
                    continue
                item[key] = val
        else:
            raise RegistryIntegrityError(f"Unknown registry op={op!r} at line {line_no}")

    def _register_aliases(self, item_id: str, aliases: list[str], *, strict: bool) -> None:
        for alias in aliases:
            if not alias:
                continue
            existing = self.alias_to_id.get(alias)
            if existing and existing != item_id:
                msg = f"Hard alias collision on {alias!r}: existing={existing} vs incoming={item_id}"
                if strict:
                    raise RegistryIntegrityError(msg)
                self.warnings.append(msg)
                continue
            self.alias_to_id[alias] = item_id

    def find_by_aliases(self, aliases: list[str]) -> tuple[str | None, list[str]]:
        """Return matched item_id (if uniquely matched) and list of all matched IDs (for collision detection)."""
        matched: list[str] = []
        for alias in aliases:
            item_id = self.alias_to_id.get(alias)
            if item_id and item_id not in matched:
                matched.append(item_id)
        if len(matched) == 1:
            return matched[0], matched
        return None, matched

    def find_title_matches(self, title: str, *, threshold: float = 0.78, limit: int = 3) -> list[dict[str, Any]]:
        """Advisory-only fuzzy title matches (never auto-merged)."""
        scored: list[tuple[float, dict[str, Any]]] = []
        for item in self.items.values():
            sim = title_similarity(title, item.get("title", ""))
            if sim >= threshold:
                scored.append((sim, item))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        return [
            {
                "item_id": item["id"],
                "title": item.get("title", ""),
                "similarity": round(sim, 3),
                "kind": item.get("kind", ""),
            }
            for sim, item in scored[:limit]
        ]

    def next_item_id(self, biz_date: str) -> str:
        prefix = f"r-{biz_date.replace('-', '')}-"
        max_seq = 0
        for item_id in self.items:
            if item_id.startswith(prefix):
                try:
                    max_seq = max(max_seq, int(item_id[len(prefix) :]))
                except ValueError:
                    pass
        return f"{prefix}{max_seq + 1:04d}"

    def make_card_path(self, item_id: str, biz_date: str, title: str) -> str:
        yyyy, mm, dd = biz_date.split("-")
        slug = safe_slug(title, max_len=60)
        return f"items/{yyyy}/{mm}/{dd}/{item_id}--{slug}.md"

    def create_item(self, item: dict[str, Any], *, run_id: str) -> dict[str, Any]:
        item_id = item["id"]
        op = {
            "op": "create",
            "id": item_id,
            "run_id": run_id,
            "ts": iso_utc(),
            "item": item,
        }
        self._fold_event(op)
        self._pending_ops.append(op)
        return self.items[item_id]

    def update_item(
        self,
        item_id: str,
        *,
        run_id: str,
        add_aliases: list[str] | None = None,
        add_sources: list[dict[str, Any]] | None = None,
        add_updates: list[dict[str, Any]] | None = None,
        set_fields: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        patch: dict[str, Any] = {}
        if add_aliases:
            patch["add_aliases"] = add_aliases
        if add_sources:
            patch["add_sources"] = add_sources
        if add_updates:
            patch["add_updates"] = add_updates
        if set_fields:
            patch["set_fields"] = set_fields
        op = {
            "op": "upsert",
            "id": item_id,
            "run_id": run_id,
            "ts": iso_utc(),
            "patch": patch,
        }
        self._fold_event(op)
        self._pending_ops.append(op)
        return self.items[item_id]

    def flush(self) -> int:
        """Append pending operations durably (or rewrite sorted snapshot atomically)."""
        if not self._pending_ops:
            return 0
        self.path.parent.mkdir(parents=True, exist_ok=True)
        existing = self.path.read_text(encoding="utf-8") if self.path.exists() else ""
        if existing and not existing.endswith("\n"):
            existing += "\n"
        new_lines = [json.dumps(op, ensure_ascii=False, sort_keys=True) for op in self._pending_ops]
        atomic_write_text(self.path, existing + "\n".join(new_lines) + "\n")
        count = len(self._pending_ops)
        self._pending_ops.clear()
        return count

    def compact(self) -> int:
        """Rewrite registry.jsonl into sorted canonical create snapshots atomically."""
        lines: list[str] = []
        now = iso_utc()
        for item_id in sorted(self.items):
            op = {
                "op": "create",
                "id": item_id,
                "run_id": "compact",
                "ts": now,
                "item": self.items[item_id],
            }
            lines.append(json.dumps(op, ensure_ascii=False, sort_keys=True))
        atomic_write_text(self.path, ("\n".join(lines) + "\n") if lines else "")
        self._pending_ops.clear()
        return len(lines)

    def due_milestone_items(self, now: datetime | None = None, *, limit: int = 15) -> list[dict[str, Any]]:
        """Return tracked papers due for active delayed code/venue milestone polling."""
        ref = now or utc_now()
        due: list[tuple[datetime, dict[str, Any]]] = []
        for item in self.items.values():
            if item.get("kind") != "paper":
                continue
            if item.get("status") not in {"must-read", "watchlist"}:
                continue
            if item.get("code_status") == "released":
                continue
            next_at = parse_iso_utc(item.get("next_code_check_at"))
            if next_at is not None and next_at <= ref:
                due.append((next_at, item))
        due.sort(key=lambda pair: pair[0])
        return [item for _, item in due[:limit]]


def compute_next_check_at(
    first_seen_iso: str,
    intervals_days: list[int],
    now: datetime | None = None,
) -> str | None:
    """Compute the next scheduled milestone check timestamp after `now`."""
    base = parse_iso_utc(first_seen_iso) or utc_now()
    ref = now or utc_now()
    for days in sorted(intervals_days):
        candidate = base + timedelta(days=days)
        if candidate > ref:
            return iso_utc(candidate)
    return None


@dataclass
class CursorStore:
    path: Path
    data: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def load(cls, path: Path) -> "CursorStore":
        if not path.exists():
            return cls(path=path, data={})
        raw = path.read_text(encoding="utf-8").strip()
        if not raw:
            return cls(path=path, data={})
        return cls(path=path, data=json.loads(raw))

    def get_source(self, source_name: str) -> dict[str, Any]:
        return dict(self.data.get("sources", {}).get(source_name, {}))

    def set_source_success(self, source_name: str, *, watermark_utc: str, extra: dict[str, Any] | None = None) -> None:
        sources = self.data.setdefault("sources", {})
        entry = dict(sources.get(source_name, {}))
        entry["last_success_utc"] = watermark_utc
        entry["status"] = "ok"
        entry["last_error"] = None
        if extra:
            entry.update(extra)
        sources[source_name] = entry

    def set_source_degraded(self, source_name: str, *, error: str) -> None:
        """Record failure WITHOUT advancing last_success_utc so recovery catches missed items."""
        sources = self.data.setdefault("sources", {})
        entry = dict(sources.get(source_name, {}))
        entry["status"] = "degraded"
        entry["last_error"] = error[:300]
        entry["last_attempt_utc"] = iso_utc()
        sources[source_name] = entry

    def set_meta(self, key: str, value: Any) -> None:
        self.data.setdefault("meta", {})[key] = value

    def get_meta(self, key: str, default: Any = None) -> Any:
        return self.data.get("meta", {}).get(key, default)

    def save(self) -> None:
        atomic_write_json(self.path, self.data)
