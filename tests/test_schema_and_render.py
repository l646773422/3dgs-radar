from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from radar.config import load_config
from radar.registry import Registry
from radar.render import render_daily_digest, render_item_card
from radar.schema import validate_decisions
from radar.utils import sha256_text

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestSchemaAndRender(unittest.TestCase):
    def setUp(self) -> None:
        self.cfg = load_config(REPO_ROOT)

    def _base_candidates(self) -> dict:
        cands = [
            {
                "candidate_id": "c-0001",
                "kind": "paper",
                "title": "Fast Splat Pruning",
                "url": "https://arxiv.org/abs/2612.01111",
                "aliases": ["arxiv:2612.01111"],
            },
            {
                "candidate_id": "c-0002",
                "kind": "paper",
                "title": "Off-topic Paper",
                "url": "https://arxiv.org/abs/2612.02222",
                "aliases": ["arxiv:2612.02222"],
            },
        ]
        import json

        return {
            "run_id": "2026-12-18-100000",
            "business_date": "2026-12-18",
            "candidates": cands,
            "candidates_sha256": sha256_text(json.dumps(cands, ensure_ascii=False, sort_keys=True)),
        }

    def test_schema_validation_enforces_rules(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            reg = Registry.load(Path(tmp) / "registry.jsonl")
            cand_doc = self._base_candidates()
            good = {
                "schema_version": 1,
                "run_id": cand_doc["run_id"],
                "business_date": cand_doc["business_date"],
                "candidates_sha256": cand_doc["candidates_sha256"],
                "generated_by": "test-bot",
                "decisions": [
                    {
                        "candidate_id": "c-0001",
                        "action": "create",
                        "merge_into": None,
                        "status": "must-read",
                        "status_reason": "high_impact_direct_fit",
                        "read_depth": "deep",
                        "tags": ["pruning-distillation", "compression-formats"],
                        "target_projects": ["3d-pipeline", "4dgs-spatial-platform"],
                        "relevance_score": 4.6,
                        "one_liner": "Prunes 65% of splats with <0.2 dB PSNR drop.",
                        "summary": "Verified from Section 4 Table 2 on Mip-NeRF360.",
                        "evidence": ["Table 2 reports 65% point reduction at -0.18 dB PSNR"],
                    },
                    {
                        "candidate_id": "c-0002",
                        "action": "create",
                        "merge_into": None,
                        "status": "skipped",
                        "status_reason": "out_of_scope",
                        "read_depth": "abstract",
                        "tags": [],
                        "target_projects": [],
                        "relevance_score": 1.0,
                        "one_liner": "",
                        "summary": "",
                    },
                ],
            }
            manifest = {"items": {"c-0001": {"hydrated_depth": "deep"}}}
            self.assertEqual(validate_decisions(good, cand_doc, self.cfg, reg, hydrated_manifest=manifest), [])

            # Uncontrolled tag rejected
            bad_tag = dict(good)
            bad_tag["decisions"] = [dict(good["decisions"][0], tags=["invented-tag"]), good["decisions"][1]]
            self.assertTrue(validate_decisions(bad_tag, cand_doc, self.cfg, reg, hydrated_manifest=manifest))

            # Skipped with LLM prose rejected
            bad_skip = dict(good)
            bad_skip["decisions"] = [good["decisions"][0], dict(good["decisions"][1], summary="Should not exist")]
            self.assertTrue(validate_decisions(bad_skip, cand_doc, self.cfg, reg, hydrated_manifest=manifest))

            # Deep read without manifest deep hydration rejected
            self.assertTrue(validate_decisions(good, cand_doc, self.cfg, reg, hydrated_manifest={"items": {}}))

    def test_skipped_card_neutral_and_zero_must_read_digest(self) -> None:
        skipped_card = render_item_card(
            {
                "id": "r-20261218-0002",
                "card_path": "items/2026/12/18/r-20261218-0002--off-topic.md",
                "title": "Off-topic Paper",
                "kind": "paper",
                "status": "skipped",
                "status_reason": "out_of_scope",
                "read_depth": "abstract",
                "url": "https://arxiv.org/abs/2612.02222",
                "one_liner": "Should never render",
                "summary": "Should never render",
                "matched_keywords": ["radiance field"],
            }
        )
        self.assertIn("out_of_scope", skipped_card)
        self.assertNotIn("Should never render", skipped_card)

        digest = render_daily_digest(
            biz_date="2026-12-18",
            run_id="run-0",
            executive_note="",
            must_reads=[],
            milestones=[],
            watchlist=[],
            ecosystem=[],
            skipped=[],
            silent_merges=0,
            source_health={"arxiv": {"status": "degraded", "count": 0, "error": "timeout"}},
            last_run_gap_days=3,
        )
        self.assertIn("今日无达到必读阈值的条目", digest)
        self.assertIn("Degraded Sources", digest)
        self.assertIn("Gap since last run: **3d**", digest)


if __name__ == "__main__":
    unittest.main()
