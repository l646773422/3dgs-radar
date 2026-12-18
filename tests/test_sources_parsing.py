from __future__ import annotations

import unittest
from pathlib import Path

from radar.config import load_config
from radar.sources import is_nontrivial_pr, matches_recall, parse_arxiv_rss_xml, parse_hn_payload
from radar.utils import canonicalize_url, extract_arxiv_id

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestSourcesParsing(unittest.TestCase):
    def setUp(self) -> None:
        self.cfg = load_config(REPO_ROOT)

    def test_recall_blocks_gaussian_process_allows_3dgs_and_pose_free(self) -> None:
        self.assertEqual(matches_recall("Scalable Gaussian Process Regression for Time Series", self.cfg), [])
        self.assertTrue(matches_recall("Compact 3D Gaussian Splatting via Pruning and Quantization", self.cfg))
        self.assertTrue(matches_recall("VGGT-2: Pose-Free 3D Feed-Forward Reconstruction from Mobile Video", self.cfg))

    def test_url_canonicalization_and_arxiv_extraction(self) -> None:
        self.assertEqual(
            canonicalize_url("https://arxiv.org/pdf/2612.01234v2.pdf?utm_source=twitter"),
            "https://arxiv.org/abs/2612.01234",
        )
        self.assertEqual(extract_arxiv_id("10.48550/arXiv.2612.01234v3"), ("2612.01234", 3))
        self.assertEqual(
            canonicalize_url("http://www.Example.com/blog/splat/?utm_medium=rss&b=2&a=1#sec"),
            "https://example.com/blog/splat?a=1&b=2",
        )

    def test_arxiv_rss_announce_type_parsing(self) -> None:
        rss_xml = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:arxiv="http://arxiv.org/schemas/atom">
  <channel>
    <item>
      <title>SplatCompress: Real-Time 4DGS Compression</title>
      <link>https://arxiv.org/abs/2612.09999v2</link>
      <description>arXiv:2612.09999v2 Announce Type: replace Abstract: We compress 4D Gaussian Splatting for WebGL2. Code: https://github.com/acme/splatcompress</description>
      <pubDate>Fri, 18 Dec 2026 00:00:00 -0500</pubDate>
      <category>cs.GR</category>
      <arxiv:announce_type>replace</arxiv:announce_type>
    </item>
    <item>
      <title>Gaussian Process Bandits for Finance</title>
      <link>https://arxiv.org/abs/2612.08888v1</link>
      <description>arXiv:2612.08888v1 Announce Type: new Abstract: Gaussian process optimization.</description>
      <pubDate>Fri, 18 Dec 2026 00:00:00 -0500</pubDate>
      <category>cs.LG</category>
      <arxiv:announce_type>new</arxiv:announce_type>
    </item>
  </channel>
</rss>"""
        parsed = parse_arxiv_rss_xml(rss_xml, self.cfg)
        self.assertEqual(len(parsed), 1)
        self.assertEqual(parsed[0]["arxiv_id"], "2612.09999")
        self.assertEqual(parsed[0]["arxiv_version"], 2)
        self.assertEqual(parsed[0]["announce_type"], "replace")
        self.assertIn("https://github.com/acme/splatcompress", parsed[0]["detected_github_urls"])

    def test_nontrivial_pr_filter(self) -> None:
        gh_cfg = self.cfg.sources["github"]
        vertical_repo = {"repo": "nerfstudio-project/gsplat", "tier": "vertical"}
        broad_repo = {"repo": "mrdoob/three.js", "tier": "broad", "pr_keywords": ["splat", "webxr"]}

        # Bot PR rejected
        ok, reason = is_nontrivial_pr({"user": {"login": "dependabot[bot]"}, "title": "bump deps"}, vertical_repo, gh_cfg)
        self.assertFalse(ok)
        self.assertEqual(reason, "bot_author")

        # Docs-only PR rejected
        ok, reason = is_nontrivial_pr(
            {"user": {"login": "alice"}, "title": "Update installation guide"},
            vertical_repo,
            gh_cfg,
            pr_files=[{"filename": "docs/install.md", "additions": 100, "deletions": 20}],
        )
        self.assertFalse(ok)
        self.assertEqual(reason, "docs_only")

        # Substantive CUDA PR accepted
        ok, _ = is_nontrivial_pr(
            {"user": {"login": "bob"}, "title": "Add fused bilateral grid backward kernel"},
            vertical_repo,
            gh_cfg,
            pr_files=[{"filename": "gsplat/cuda/csrc/bilateral.cu", "additions": 180, "deletions": 12}],
        )
        self.assertTrue(ok)

        # Broad repo rejects unrelated PR, accepts WebXR PR
        ok_unrel, _ = is_nontrivial_pr({"user": {"login": "dev"}, "title": "Fix TorusGeometry UV"}, broad_repo, gh_cfg)
        self.assertFalse(ok_unrel)
        ok_xr, _ = is_nontrivial_pr({"user": {"login": "dev"}, "title": "WebXR: support foveated stereo layers"}, broad_repo, gh_cfg)
        self.assertTrue(ok_xr)

    def test_hn_payload_parsing(self) -> None:
        payload = {
            "hits": [
                {"objectID": "111", "title": "WebGPU 3D Gaussian Splatting Renderer", "url": "https://example.com/splat", "points": 85, "num_comments": 12, "created_at": "2026-12-18T01:00:00Z"},
                {"objectID": "222", "title": "Low score 3DGS post", "url": "https://example.com/low", "points": 3, "num_comments": 0},
            ]
        }
        items = parse_hn_payload(payload, self.cfg, min_points=10)
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["aliases"][0], "hn:111")


if __name__ == "__main__":
    unittest.main()
