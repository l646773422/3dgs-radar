from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

from radar.cli import _dedup_and_annotate, main as radar_main
from radar.config import load_config
from radar.registry import CursorStore, Registry
from radar.utils import parse_iso_utc

REPO_ROOT = Path(__file__).resolve().parents[1]


def _setup_temp_repo(tmp_dir: Path, *, with_bare_remote: bool = False) -> tuple[Path, Path | None]:
    repo = tmp_dir / "3dgs-radar"
    repo.mkdir()
    for name in (".gitattributes", ".gitignore", "README.md", "AGENTS.md", "pyproject.toml"):
        shutil.copy2(REPO_ROOT / name, repo / name)
    shutil.copytree(REPO_ROOT / "config", repo / "config")
    (repo / "state").mkdir()
    (repo / "state" / "registry.jsonl").write_text("", encoding="utf-8")
    (repo / "state" / "cursors.json").write_text("{}\n", encoding="utf-8")

    subprocess.run(["git", "init", "-b", "main"], cwd=str(repo), check=True, capture_output=True)
    subprocess.run(["git", "config", "user.name", "test-bot"], cwd=str(repo), check=True, capture_output=True)
    subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=str(repo), check=True, capture_output=True)
    subprocess.run(["git", "add", "."], cwd=str(repo), check=True, capture_output=True)
    subprocess.run(["git", "commit", "-m", "init"], cwd=str(repo), check=True, capture_output=True)

    bare: Path | None = None
    if with_bare_remote:
        bare = tmp_dir / "origin.git"
        subprocess.run(["git", "init", "--bare", str(bare)], check=True, capture_output=True)
        subprocess.run(["git", "remote", "add", "origin", str(bare)], cwd=str(repo), check=True, capture_output=True)
        subprocess.run(["git", "push", "-u", "origin", "main"], cwd=str(repo), check=True, capture_output=True)
    return repo, bare


class TestEndToEndDrills(unittest.TestCase):
    def test_drills_idempotency_degraded_watermark_milestone_and_push_recovery(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo, _bare = _setup_temp_repo(tmp_path, with_bare_remote=True)

            # Day 1 fixture: 1 paper (no code yet) + 1 degraded source
            day1_fixture = tmp_path / "day1.json"
            day1_fixture.write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "kind": "paper",
                                "title": "UltraCompact 4DGS for WebXR",
                                "url": "https://arxiv.org/abs/2612.05555",
                                "aliases": ["arxiv:2612.05555"],
                                "source": "arxiv_rss",
                                "arxiv_id": "2612.05555",
                                "arxiv_version": 1,
                                "snippet": "Compact 4DGS for real-time WebXR.",
                                "matched_keywords": ["4dgs", "webxr"],
                            }
                        ],
                        "source_health": {
                            "arxiv": {"status": "ok", "count": 1},
                            "huggingface_daily": {"status": "degraded", "count": 0, "error": "proxy timeout"},
                        },
                        "pending_watermarks": {
                            "arxiv": {"watermark_utc": "2026-12-18T02:00:00Z"},
                        },
                    }
                ),
                encoding="utf-8",
            )

            rc = radar_main(
                ["--repo", str(repo), "fetch", "--run", "run-day1", "--date", "2026-12-18", "--offline-fixture", str(day1_fixture)]
            )
            self.assertEqual(rc, 0)
            cand_doc = json.loads((repo / "runs" / "run-day1" / "candidates.json").read_text(encoding="utf-8"))

            dec_doc = {
                "schema_version": 1,
                "run_id": "run-day1",
                "business_date": "2026-12-18",
                "candidates_sha256": cand_doc["candidates_sha256"],
                "generated_by": "test-bot",
                "executive_note": "One strong 4DGS streaming paper today.",
                "decisions": [
                    {
                        "candidate_id": "c-0001",
                        "action": "create",
                        "merge_into": None,
                        "status": "must-read",
                        "status_reason": "high_impact_direct_fit",
                        "read_depth": "abstract",
                        "tags": ["4dgs-dynamic", "web-xr-webgpu", "compression-formats"],
                        "target_projects": ["4dgs-spatial-platform"],
                        "relevance_score": 4.7,
                        "one_liner": "Streams compact 4DGS chunks directly in WebXR.",
                        "summary": "Abstract claims 8x compression with WebGL2 decoder.",
                        "code_status": "none",
                        "evidence": ["Abstract only; awaiting code release"],
                    }
                ],
            }
            (repo / "runs" / "run-day1" / "decisions.json").write_text(json.dumps(dec_doc), encoding="utf-8")

            # Apply + Push
            self.assertEqual(radar_main(["--repo", str(repo), "apply", "--run", "run-day1", "--push"]), 0)

            # Verify Drill 2: degraded source did NOT advance watermark, healthy source DID
            cursors = CursorStore.load(repo / "state" / "cursors.json")
            self.assertEqual(cursors.get_source("arxiv")["last_success_utc"], "2026-12-18T02:00:00Z")
            self.assertEqual(cursors.get_source("huggingface_daily")["status"], "degraded")
            self.assertIsNone(cursors.get_source("huggingface_daily").get("last_success_utc"))

            # Verify Drill 1: duplicate apply is a no-op
            head_before = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(repo), check=True, capture_output=True, text=True).stdout.strip()
            self.assertEqual(radar_main(["--repo", str(repo), "apply", "--run", "run-day1", "--push"]), 0)
            head_after = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(repo), check=True, capture_output=True, text=True).stdout.strip()
            self.assertEqual(head_before, head_after)

            # Verify Drill 5: simulate crash right after push (stage stuck at 'applied')
            state_path = repo / "runs" / "run-day1" / "state.json"
            st = json.loads(state_path.read_text(encoding="utf-8"))
            st["stage"] = "applied"
            state_path.write_text(json.dumps(st), encoding="utf-8")
            self.assertEqual(radar_main(["--repo", str(repo), "apply", "--run", "run-day1", "--push"]), 0)
            st_after = json.loads(state_path.read_text(encoding="utf-8"))
            self.assertEqual(st_after["stage"], "pushed")
            head_after2 = subprocess.run(["git", "rev-parse", "HEAD"], cwd=str(repo), check=True, capture_output=True, text=True).stdout.strip()
            self.assertEqual(head_before, head_after2)

            # Verify Drill 3: Day 14 delayed code-release milestone resurfaces without duplicating card
            reg = Registry.load(repo / "state" / "registry.jsonl")
            item_id = "r-20261218-0001"
            orig_card_path = reg.items[item_id]["card_path"]

            day14_fixture = tmp_path / "day14.json"
            day14_fixture.write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "kind": "milestone",
                                "milestone_type": "code_released",
                                "milestone_target_id": item_id,
                                "event_id": f"milestone:{item_id}:code_released:987654",
                                "title": "[Code Released] UltraCompact 4DGS for WebXR",
                                "url": "https://github.com/acme/ultracompress-4dgs",
                                "aliases": ["github_repo_id:987654"],
                                "source": "milestone_poller",
                                "code_status": "released",
                                "code_url": "https://github.com/acme/ultracompress-4dgs",
                                "license": "MIT",
                                "snippet": "Official code released with MIT license.",
                            }
                        ],
                        "source_health": {"milestone_poller": {"status": "ok", "count": 1}},
                        "pending_watermarks": {},
                    }
                ),
                encoding="utf-8",
            )
            self.assertEqual(
                radar_main(["--repo", str(repo), "fetch", "--run", "run-day14", "--date", "2027-01-01", "--offline-fixture", str(day14_fixture)]),
                0,
            )
            cand14 = json.loads((repo / "runs" / "run-day14" / "candidates.json").read_text(encoding="utf-8"))
            dec14 = {
                "schema_version": 1,
                "run_id": "run-day14",
                "business_date": "2027-01-01",
                "candidates_sha256": cand14["candidates_sha256"],
                "generated_by": "test-bot",
                "decisions": [
                    {
                        "candidate_id": "c-0001",
                        "action": "milestone_update",
                        "merge_into": item_id,
                        "status": "must-read",
                        "status_reason": "milestone_update",
                        "read_depth": "metadata",
                        "tags": ["4dgs-dynamic", "compression-formats"],
                        "target_projects": ["4dgs-spatial-platform"],
                        "relevance_score": 4.8,
                        "one_liner": "Official MIT code dropped for UltraCompact 4DGS.",
                        "summary": "Milestone update.",
                        "code_status": "released",
                        "code_url": "https://github.com/acme/ultracompress-4dgs",
                        "license": "MIT",
                        "milestone_note": "Official MIT-licensed implementation released on GitHub.",
                    }
                ],
            }
            (repo / "runs" / "run-day14" / "decisions.json").write_text(json.dumps(dec14), encoding="utf-8")
            self.assertEqual(radar_main(["--repo", str(repo), "apply", "--run", "run-day14", "--push", "--weekly"]), 0)

            reg2 = Registry.load(repo / "state" / "registry.jsonl")
            self.assertEqual(len(reg2.items), 1)
            self.assertEqual(reg2.items[item_id]["card_path"], orig_card_path)
            self.assertEqual(reg2.items[item_id]["code_status"], "released")
            self.assertIsNone(reg2.items[item_id]["next_code_check_at"])
            card_md = (repo / orig_card_path).read_text(encoding="utf-8")
            self.assertIn("## Updates", card_md)
            self.assertIn("Official MIT-licensed implementation released", card_md)
            digest14 = (repo / "digests" / "2027-01-01.md").read_text(encoding="utf-8")
            self.assertIn("既往追踪 · 重要更新", digest14)
            self.assertTrue((repo / "weekly" / "2026-W53.md").exists() or (repo / "weekly" / "2027-W01.md").exists())

    def test_drill_privacy_and_secret_leak_blocked_before_mutation(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo, _ = _setup_temp_repo(tmp_path)
            (repo / "config" / "local.toml").write_text(
                '[privacy]\ndeny_terms = ["secret-project-phoenix"]\n', encoding="utf-8"
            )
            fix = tmp_path / "f.json"
            fix.write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "kind": "paper",
                                "title": "Leaky Test Paper",
                                "url": "https://arxiv.org/abs/2612.07777",
                                "aliases": ["arxiv:2612.07777"],
                                "source": "arxiv_rss",
                            }
                        ],
                        "source_health": {"arxiv": {"status": "ok", "count": 1}},
                        "pending_watermarks": {},
                    }
                ),
                encoding="utf-8",
            )
            self.assertEqual(
                radar_main(["--repo", str(repo), "fetch", "--run", "run-leak", "--date", "2026-12-18", "--offline-fixture", str(fix)]),
                0,
            )
            cand = json.loads((repo / "runs" / "run-leak" / "candidates.json").read_text(encoding="utf-8"))
            leaky_dec = {
                "schema_version": 1,
                "run_id": "run-leak",
                "business_date": "2026-12-18",
                "candidates_sha256": cand["candidates_sha256"],
                "generated_by": "test-bot",
                "decisions": [
                    {
                        "candidate_id": "c-0001",
                        "action": "create",
                        "merge_into": None,
                        "status": "watchlist",
                        "status_reason": "promising_reference",
                        "read_depth": "abstract",
                        "tags": ["reconstruction"],
                        "target_projects": ["3d-pipeline"],
                        "relevance_score": 3.5,
                        "one_liner": "Helps secret-project-phoenix on C:\\Users\\alice\\work.",
                        "summary": "Also leaks ghp_1234567890abcdef1234567890abcdef.",
                    }
                ],
            }
            (repo / "runs" / "run-leak" / "decisions.json").write_text(json.dumps(leaky_dec), encoding="utf-8")

            rc = radar_main(["--repo", str(repo), "apply", "--run", "run-leak"])
            self.assertEqual(rc, 3)
            # Verify all 3 violation classes are caught (secret, JSON-escaped Windows path, deny_term)
            from radar.config import load_config
            from radar.guard import scan_text

            v = scan_text(json.dumps(leaky_dec), "decisions.json", load_config(repo))
            self.assertTrue(any("SECRET:github_classic_token" in x for x in v))
            self.assertTrue(any("LOCAL_PATH:windows_abs_path" in x for x in v))
            self.assertTrue(any("DENY_TERM" in x for x in v))
            # Zero state mutation!
            reg = Registry.load(repo / "state" / "registry.jsonl")
            self.assertEqual(len(reg.items), 0)
            self.assertFalse((repo / "digests" / "2026-12-18.md").exists())

    def test_silent_merge_preserves_detected_github_urls_offline_and_online(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            repo, _ = _setup_temp_repo(tmp_path)

            # Day 1: create tracked paper with code_status="none" and no code_url
            day1_fix = tmp_path / "d1.json"
            day1_fix.write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "kind": "paper",
                                "title": "SparseStream 4DGS",
                                "url": "https://arxiv.org/abs/2612.04444",
                                "aliases": ["arxiv:2612.04444"],
                                "source": "arxiv_rss",
                                "arxiv_id": "2612.04444",
                                "arxiv_version": 1,
                                "snippet": "Compact streaming 4DGS.",
                                "matched_keywords": ["4dgs"],
                            }
                        ],
                        "source_health": {"arxiv": {"status": "ok", "count": 1}},
                        "pending_watermarks": {},
                    }
                ),
                encoding="utf-8",
            )
            self.assertEqual(
                radar_main(["--repo", str(repo), "fetch", "--run", "run-1", "--date", "2026-12-18", "--offline-fixture", str(day1_fix)]),
                0,
            )
            cand1 = json.loads((repo / "runs" / "run-1" / "candidates.json").read_text(encoding="utf-8"))
            dec1 = {
                "schema_version": 1,
                "run_id": "run-1",
                "business_date": "2026-12-18",
                "candidates_sha256": cand1["candidates_sha256"],
                "generated_by": "test-bot",
                "decisions": [
                    {
                        "candidate_id": "c-0001",
                        "action": "create",
                        "merge_into": None,
                        "status": "must-read",
                        "status_reason": "high_impact_direct_fit",
                        "read_depth": "abstract",
                        "tags": ["4dgs-dynamic"],
                        "target_projects": ["4dgs-spatial-platform"],
                        "relevance_score": 4.5,
                        "one_liner": "Streams 4DGS.",
                        "summary": "Abstract summary.",
                        "code_status": "none",
                    }
                ],
            }
            (repo / "runs" / "run-1" / "decisions.json").write_text(json.dumps(dec1), encoding="utf-8")
            self.assertEqual(radar_main(["--repo", str(repo), "apply", "--run", "run-1", "--no-commit"]), 0)

            reg1 = Registry.load(repo / "state" / "registry.jsonl")
            item_id = "r-20261218-0001"
            self.assertIsNone(reg1.items[item_id]["code_url"])
            self.assertEqual(reg1.items[item_id]["code_status"], "none")

            # Part A (Online): _dedup_and_annotate inspects repo via classify_github_repo_code_status
            cfg = load_config(repo)
            now_dt = datetime(2026, 12, 19, 2, 0, 0, tzinfo=timezone.utc)
            hf_raw = [
                {
                    "kind": "paper",
                    "title": "SparseStream 4DGS",
                    "url": "https://arxiv.org/abs/2612.04444",
                    "aliases": ["arxiv:2612.04444", "url:https://huggingface.co/papers/2612.04444"],
                    "source": "huggingface_daily",
                    "detected_github_urls": ["https://github.com/acme/sparsestream-4dgs"],
                },
                # Also simulate milestone_poller emitting the same event_id in the same run -> must deduplicate!
                {
                    "kind": "milestone",
                    "milestone_type": "code_released",
                    "milestone_target_id": item_id,
                    "event_id": f"milestone:{item_id}:code_released:555123",
                    "title": "[Code Released] SparseStream 4DGS",
                    "url": "https://github.com/acme/sparsestream-4dgs",
                    "aliases": ["github_repo_id:555123"],
                    "source": "milestone_poller",
                    "code_status": "released",
                    "code_url": "https://github.com/acme/sparsestream-4dgs",
                },
            ]
            released_repo_info = {
                "repo": "acme/sparsestream-4dgs",
                "repo_id": 555123,
                "url": "https://github.com/acme/sparsestream-4dgs",
                "code_status": "released",
                "code_files": 14,
                "license": "MIT",
                "stars": 88,
                "pushed_at": "2026-12-19T00:00:00Z",
            }
            with mock.patch("radar.cli.classify_github_repo_code_status", return_value=released_repo_info) as mock_cls:
                cands_on, sm_on, col_on = _dedup_and_annotate(
                    hf_raw, reg1, client=object(), cfg=cfg, now=now_dt  # type: ignore[arg-type]
                )
                self.assertEqual(mock_cls.call_count, 1)
                self.assertEqual(col_on, [])
                self.assertEqual(sm_on, [])
                self.assertEqual(len(cands_on), 1)
                self.assertEqual(cands_on[0]["kind"], "milestone")
                self.assertEqual(cands_on[0]["milestone_type"], "code_released")
                self.assertEqual(cands_on[0]["milestone_target_id"], item_id)
                self.assertEqual(cands_on[0]["event_id"], f"milestone:{item_id}:code_released:555123")
                self.assertEqual(cands_on[0]["code_url"], "https://github.com/acme/sparsestream-4dgs")

            # Verify idempotency: if event_id is already in registry.event_ids, no duplicate milestone is emitted
            reg1.event_ids.add(f"milestone:{item_id}:code_released:555123")
            with mock.patch("radar.cli.classify_github_repo_code_status", return_value=released_repo_info):
                cands_dup, _, _ = _dedup_and_annotate(
                    [hf_raw[0]], reg1, client=object(), cfg=cfg, now=now_dt  # type: ignore[arg-type]
                )
                self.assertEqual(cands_dup, [])

            # Online placeholder classification: stays in silent_merges with placeholder metadata (no false milestone)
            placeholder_repo_info = {
                "repo": "acme/sparsestream-4dgs",
                "repo_id": 555123,
                "url": "https://github.com/acme/sparsestream-4dgs",
                "code_status": "placeholder",
                "code_files": 0,
                "license": None,
                "stars": 12,
                "pushed_at": "2026-12-19T00:00:00Z",
            }
            with mock.patch("radar.cli.classify_github_repo_code_status", return_value=placeholder_repo_info):
                cands_ph, sm_ph, _ = _dedup_and_annotate(
                    [hf_raw[0]], reg1, client=object(), cfg=cfg, now=now_dt  # type: ignore[arg-type]
                )
                self.assertEqual(cands_ph, [])
                self.assertEqual(len(sm_ph), 1)
                self.assertEqual(sm_ph[0]["discovered_code_url"], "https://github.com/acme/sparsestream-4dgs")
                self.assertEqual(sm_ph[0]["discovered_code_status"], "placeholder")
                self.assertFalse(sm_ph[0]["schedule_immediate_code_check"])

            # Online inspection transient failure: gracefully falls back to silent_merge with immediate check
            with mock.patch("radar.cli.classify_github_repo_code_status", side_effect=RuntimeError("github 503")):
                cands_err, sm_err, _ = _dedup_and_annotate(
                    [hf_raw[0]], reg1, client=object(), cfg=cfg, now=now_dt  # type: ignore[arg-type]
                )
                self.assertEqual(cands_err, [])
                self.assertEqual(len(sm_err), 1)
                self.assertEqual(sm_err[0]["discovered_code_url"], "https://github.com/acme/sparsestream-4dgs")
                self.assertTrue(sm_err[0]["schedule_immediate_code_check"])

            # Part B (Offline fixture): zero network calls, propagates code_url + schedules immediate check
            day2_fix = tmp_path / "d2.json"
            day2_fix.write_text(
                json.dumps(
                    {
                        "items": [
                            {
                                "kind": "paper",
                                "title": "SparseStream 4DGS",
                                "url": "https://arxiv.org/abs/2612.04444",
                                "aliases": ["arxiv:2612.04444", "url:https://huggingface.co/papers/2612.04444"],
                                "source": "huggingface_daily",
                                "detected_github_urls": ["https://github.com/acme/sparsestream-4dgs"],
                            }
                        ],
                        "source_health": {"huggingface_daily": {"status": "ok", "count": 1}},
                        "pending_watermarks": {},
                    }
                ),
                encoding="utf-8",
            )
            with mock.patch("radar.cli.classify_github_repo_code_status", side_effect=AssertionError("No network in offline fixture")):
                self.assertEqual(
                    radar_main(["--repo", str(repo), "fetch", "--run", "run-2", "--date", "2026-12-19", "--offline-fixture", str(day2_fix)]),
                    0,
                )
            cand2 = json.loads((repo / "runs" / "run-2" / "candidates.json").read_text(encoding="utf-8"))
            self.assertEqual(cand2["candidates"], [])
            self.assertEqual(len(cand2["silent_merges"]), 1)
            self.assertEqual(cand2["silent_merges"][0]["discovered_code_url"], "https://github.com/acme/sparsestream-4dgs")
            self.assertTrue(cand2["silent_merges"][0]["schedule_immediate_code_check"])

            dec2 = {
                "schema_version": 1,
                "run_id": "run-2",
                "business_date": "2026-12-19",
                "candidates_sha256": cand2["candidates_sha256"],
                "generated_by": "test-bot",
                "decisions": [],
            }
            (repo / "runs" / "run-2" / "decisions.json").write_text(json.dumps(dec2), encoding="utf-8")
            self.assertEqual(radar_main(["--repo", str(repo), "apply", "--run", "run-2", "--no-commit"]), 0)

            reg2 = Registry.load(repo / "state" / "registry.jsonl")
            updated = reg2.items[item_id]
            self.assertEqual(updated["code_url"], "https://github.com/acme/sparsestream-4dgs")
            self.assertIsNotNone(updated["next_code_check_at"])
            # Scheduled immediately (due now)
            due_now = reg2.due_milestone_items(now=parse_iso_utc(updated["next_code_check_at"]))
            self.assertEqual([it["id"] for it in due_now], [item_id])
            # Re-rendered card displays the newly discovered GitHub link
            card_md = (repo / updated["card_path"]).read_text(encoding="utf-8")
            self.assertIn("https://github.com/acme/sparsestream-4dgs", card_md)


if __name__ == "__main__":
    unittest.main()
