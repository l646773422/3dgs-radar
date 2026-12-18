from __future__ import annotations

import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from radar.registry import Registry, RegistryIntegrityError, compute_next_check_at
from radar.utils import iso_utc, safe_slug


class TestRegistryAndDedup(unittest.TestCase):
    def test_immutable_id_stable_path_and_alias_addition(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            reg_path = Path(tmp) / "registry.jsonl"
            reg = Registry.load(reg_path)
            iid = reg.next_item_id("2026-12-18")
            self.assertEqual(iid, "r-20261218-0001")
            cpath = reg.make_card_path(iid, "2026-12-18", "Fast 4DGS Streaming on WebXR")
            self.assertEqual(cpath, "items/2026/12/18/r-20261218-0001--fast-4dgs-streaming-on-webxr.md")

            reg.create_item(
                {
                    "id": iid,
                    "card_path": cpath,
                    "title": "Fast 4DGS Streaming on WebXR",
                    "kind": "paper",
                    "aliases": ["github_repo_id:123456"],
                    "status": "must-read",
                    "first_seen": "2026-12-18T02:00:00Z",
                    "first_seen_date": "2026-12-18",
                    "updates": [],
                },
                run_id="run-1",
            )
            # Later arXiv arrives; attempt to mutate card_path/id must be ignored while alias is added
            reg.update_item(
                iid,
                run_id="run-2",
                add_aliases=["arxiv:2612.01234"],
                set_fields={"card_path": "items/hacked.md", "id": "other", "title": "Renamed v2 Title"},
            )
            reg.flush()

            reloaded = Registry.load(reg_path)
            item = reloaded.items[iid]
            self.assertEqual(item["id"], iid)
            self.assertEqual(item["card_path"], cpath)
            self.assertEqual(item["title"], "Renamed v2 Title")
            matched, all_m = reloaded.find_by_aliases(["arxiv:2612.01234"])
            self.assertEqual(matched, iid)
            self.assertEqual(all_m, [iid])

    def test_hard_alias_collision_raises(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            reg_path = Path(tmp) / "registry.jsonl"
            reg = Registry.load(reg_path)
            reg.create_item(
                {"id": "r-20261218-0001", "card_path": "items/2026/12/18/a.md", "title": "A", "aliases": ["arxiv:2612.00001"]},
                run_id="r1",
            )
            with self.assertRaises(RegistryIntegrityError):
                reg.create_item(
                    {"id": "r-20261218-0002", "card_path": "items/2026/12/18/b.md", "title": "B", "aliases": ["arxiv:2612.00001"]},
                    run_id="r1",
                )

    def test_corrupt_tail_recovers_but_mid_corrupt_blocks(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            reg_path = Path(tmp) / "registry.jsonl"
            reg = Registry.load(reg_path)
            reg.create_item(
                {"id": "r-20261218-0001", "card_path": "items/2026/12/18/a.md", "title": "A", "aliases": ["arxiv:2612.00001"]},
                run_id="r1",
            )
            reg.flush()
            # Append truncated last line
            with open(reg_path, "a", encoding="utf-8") as fh:
                fh.write('{"op":"upsert","id":"r-20261218-0001"')
            loaded = Registry.load(reg_path)
            self.assertEqual(len(loaded.items), 1)
            self.assertEqual(len(loaded.warnings), 1)

            # Put a valid line AFTER the corrupt line -> mid-file corruption must fail closed
            with open(reg_path, "a", encoding="utf-8") as fh:
                fh.write('\n{"op":"upsert","id":"r-20261218-0001","patch":{}}\n')
            with self.assertRaises(RegistryIntegrityError):
                Registry.load(reg_path)

    def test_event_id_dedup_and_milestone_schedule(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            reg_path = Path(tmp) / "registry.jsonl"
            reg = Registry.load(reg_path)
            base_dt = datetime(2026, 12, 1, 2, 0, 0, tzinfo=timezone.utc)
            next_at = compute_next_check_at(iso_utc(base_dt), [3, 7, 14, 30], now=base_dt)
            self.assertEqual(next_at, "2026-12-04T02:00:00Z")

            reg.create_item(
                {
                    "id": "r-20261201-0001",
                    "card_path": "items/2026/12/01/r-20261201-0001--demo.md",
                    "title": "Demo Paper",
                    "kind": "paper",
                    "status": "must-read",
                    "code_status": "none",
                    "first_seen": iso_utc(base_dt),
                    "next_code_check_at": next_at,
                    "aliases": ["arxiv:2612.00111"],
                    "updates": [],
                },
                run_id="r1",
            )
            due_early = reg.due_milestone_items(now=base_dt + timedelta(days=2))
            self.assertEqual(len(due_early), 0)
            due_day3 = reg.due_milestone_items(now=base_dt + timedelta(days=3, minutes=1))
            self.assertEqual(len(due_day3), 1)

            upd = {"event_id": "milestone:r-20261201-0001:code_released:999", "date": "2026-12-15", "type": "code_released", "note": "Released"}
            reg.update_item("r-20261201-0001", run_id="r2", add_updates=[upd])
            reg.update_item("r-20261201-0001", run_id="r3", add_updates=[upd])
            self.assertEqual(len(reg.items["r-20261201-0001"]["updates"]), 1)

            reg.flush()
            self.assertEqual(reg.compact(), 1)
            reloaded = Registry.load(reg_path)
            self.assertEqual(len(reloaded.items["r-20261201-0001"]["updates"]), 1)

    def test_windows_reserved_slug(self) -> None:
        self.assertEqual(safe_slug("CON"), "con-item")
        self.assertEqual(safe_slug("NUL"), "nul-item")
        self.assertLessEqual(len(safe_slug("a" * 120)), 60)


if __name__ == "__main__":
    unittest.main()
