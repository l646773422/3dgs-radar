from __future__ import annotations

import copy
import tempfile
import unittest
import urllib.error
from datetime import datetime, timezone
from email.message import Message
from pathlib import Path
from unittest import mock

from radar.config import HttpClient, load_config
from radar.registry import CursorStore
from radar.sources import (
    collect_github_radar,
    collect_github_repos,
    collect_npm,
    is_nontrivial_pr,
    is_npm_prerelease,
    is_spam_github_repo,
    matches_recall,
    parse_arxiv_rss_xml,
    parse_hn_payload,
)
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

    def test_hard_negative_phrases_reject_even_with_strong_3dgs_anchors(self) -> None:
        # Out-of-scope domain terms must reject even when strong 3DGS anchors are present
        self.assertEqual(
            matches_recall(
                "ReSurf-Endo: High-Fidelity Surface Reconstruction for Endoscopy via 2D Gaussian Splatting (2DGS)",
                self.cfg,
            ),
            [],
        )
        for domain_text in (
            "Laparoscopic 3DGS Scene Reconstruction",
            "Colonoscopy 3D Gaussian Splatting",
            "Histopathology Whole-Slide Gaussian Splatting",
            "Remote Sensing 3DGS Building Reconstruction",
            "Hyperspectral 3D Gaussian Splatting",
            "Cardiac MRI Dynamic 4DGS",
            "X-Ray Cone-Beam CT via 3D Gaussian Splatting",
        ):
            self.assertEqual(matches_recall(domain_text, self.cfg), [], f"Should reject: {domain_text}")

        # Ambiguous math terms remain bypassed when strong 3DGS anchor is present
        self.assertTrue(
            matches_recall("Robust 3D Gaussian Splatting under Gaussian Noise and Camera Blur", self.cfg)
        )
        # Ambiguous math terms still reject weak non-3DGS matches
        self.assertEqual(
            matches_recall("Radiance Field Estimation with Gaussian Process Priors", self.cfg),
            [],
        )

    def test_npm_config_prerelease_filter_and_per_package_isolation(self) -> None:
        npm_cfg = self.cfg.sources["npm"]
        self.assertNotIn("@playcanvas/supersplat", npm_cfg["packages"])
        self.assertTrue(npm_cfg.get("skip_prereleases", False))

        self.assertTrue(is_npm_prerelease("2.25.0-beta.27"))
        self.assertTrue(is_npm_prerelease("2.25.0-preview.0"))
        self.assertTrue(is_npm_prerelease("2.26.0-beta.1"))
        self.assertTrue(is_npm_prerelease("1.0.0-rc.1+build.1"))
        self.assertFalse(is_npm_prerelease("2.25.0"))
        self.assertFalse(is_npm_prerelease("1.2.3+20261220"))

        now = datetime(2026, 12, 21, 2, 0, 0, tzinfo=timezone.utc)
        cfg_copy = copy.deepcopy(self.cfg)
        cfg_copy.sources["npm"]["packages"] = ["playcanvas", "broken-pkg", "three"]
        cfg_copy.sources["npm"]["skip_prereleases"] = True

        with tempfile.TemporaryDirectory() as tmp:
            cursors = CursorStore.load(Path(tmp) / "cursors.json")
            # Simulate legacy top-level npm watermark for backward compatibility
            cursors.set_source_success("npm", watermark_utc="2026-12-19T00:00:00Z")

            class _FakeNpmClient:
                def get_json(self, url: str, **_kwargs: object) -> tuple[dict, dict]:
                    if "broken-pkg" in url:
                        err = urllib.error.HTTPError(url, 404, "Not Found", Message(), None)
                        err.close()
                        raise err
                    if url.endswith("/playcanvas"):
                        return {
                            "time": {
                                "created": "2020-01-01T00:00:00Z",
                                "modified": "2026-12-20T12:00:00Z",
                                "2.25.0-beta.27": "2026-12-20T05:00:00Z",
                                "2.25.0-preview.0": "2026-12-20T06:00:00Z",
                                "2.26.0-beta.1": "2026-12-20T07:00:00Z",
                                "2.25.0": "2026-12-20T08:00:00Z",
                                "2.24.0": "2026-12-10T08:00:00Z",
                            }
                        }, {}
                    if url.endswith("/three"):
                        return {
                            "time": {
                                "0.172.0": "2026-12-20T10:00:00Z",
                            }
                        }, {}
                    raise AssertionError(f"Unexpected URL: {url}")

            items, info = collect_npm(_FakeNpmClient(), cfg_copy, cursors, now=now)  # type: ignore[arg-type]
            titles = [it["title"] for it in items]
            self.assertEqual(sorted(titles), ["npm playcanvas@2.25.0", "npm three@0.172.0"])
            self.assertEqual(info["status"], "degraded")
            self.assertEqual(info["degraded_packages"], ["broken-pkg"])
            self.assertEqual(info["per_package"]["npm:playcanvas"]["status"], "ok")
            self.assertEqual(info["per_package"]["npm:playcanvas"]["watermark_utc"], "2026-12-21T02:00:00Z")
            self.assertEqual(info["per_package"]["npm:three"]["status"], "ok")
            self.assertEqual(info["per_package"]["npm:three"]["watermark_utc"], "2026-12-21T02:00:00Z")
            self.assertEqual(info["per_package"]["npm:broken-pkg"]["status"], "degraded")
            self.assertNotIn("watermark_utc", info["per_package"]["npm:broken-pkg"])

            # When skip_prereleases is disabled, prereleases are included
            cfg_copy.sources["npm"]["skip_prereleases"] = False
            items_pre, _ = collect_npm(_FakeNpmClient(), cfg_copy, cursors, now=now)  # type: ignore[arg-type]
            self.assertIn("npm playcanvas@2.25.0-beta.27", [it["title"] for it in items_pre])

    def test_http_client_bounded_5xx_retry_vs_404_fast_fail(self) -> None:
        client = HttpClient(self.cfg)

        class _FakeResp:
            def __init__(self, body: bytes) -> None:
                self._body = body
                self.headers = {"Content-Type": "application/json"}

            def read(self) -> bytes:
                return self._body

            def __enter__(self) -> "_FakeResp":
                return self

            def __exit__(self, *_args: object) -> None:
                return None

        # 1. Transient 503 fails twice, succeeds on 3rd attempt with exponential backoff
        calls = {"n": 0}

        def _open_503_then_ok(req: object, timeout: int = 25) -> _FakeResp:
            calls["n"] += 1
            if calls["n"] < 3:
                raise urllib.error.HTTPError("https://api.github.com/repos/nianticlabs/spz", 503, "Service Unavailable", Message(), None)
            return _FakeResp(b'{"ok": true}')

        with mock.patch.object(client.opener, "open", side_effect=_open_503_then_ok), mock.patch("radar.config.time.sleep") as mock_sleep:
            data, _ = client.get_json("https://api.github.com/repos/nianticlabs/spz")
            self.assertEqual(data, {"ok": True})
            self.assertEqual(calls["n"], 3)
            self.assertEqual(mock_sleep.call_count, 2)
            # Exponential backoff: 2nd delay strictly greater than 1st delay
            d1 = mock_sleep.call_args_list[0].args[0]
            d2 = mock_sleep.call_args_list[1].args[0]
            self.assertGreater(d2, d1)

        # 2. Persistent 503 stops after 3 total attempts (retries=2)
        calls_persist = {"n": 0}

        def _open_always_503(req: object, timeout: int = 25) -> _FakeResp:
            calls_persist["n"] += 1
            raise urllib.error.HTTPError("https://example.com", 503, "Service Unavailable", Message(), None)

        with mock.patch.object(client.opener, "open", side_effect=_open_always_503), mock.patch("radar.config.time.sleep") as mock_sleep:
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                client.get_bytes("https://example.com")
            self.assertEqual(ctx.exception.code, 503)
            ctx.exception.close()
            self.assertEqual(calls_persist["n"], 3)
            self.assertEqual(mock_sleep.call_count, 2)

        # 3. 404 fails fast with zero retries and zero sleeps
        calls_404 = {"n": 0}

        def _open_404(req: object, timeout: int = 25) -> _FakeResp:
            calls_404["n"] += 1
            raise urllib.error.HTTPError("https://registry.npmjs.org/missing", 404, "Not Found", Message(), None)

        with mock.patch.object(client.opener, "open", side_effect=_open_404), mock.patch("radar.config.time.sleep") as mock_sleep:
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                client.get_bytes("https://registry.npmjs.org/missing")
            self.assertEqual(ctx.exception.code, 404)
            ctx.exception.close()
            self.assertEqual(calls_404["n"], 1)
            self.assertEqual(mock_sleep.call_count, 0)

        # 4. 429 respects Retry-After header (capped at max_backoff_sec)
        calls_429 = {"n": 0}

        def _open_429_then_ok(req: object, timeout: int = 25) -> _FakeResp:
            calls_429["n"] += 1
            if calls_429["n"] == 1:
                hdrs = Message()
                hdrs["Retry-After"] = "5"
                raise urllib.error.HTTPError("https://api.github.com/rate", 429, "Too Many Requests", hdrs, None)
            return _FakeResp(b"ok429")

        with mock.patch.object(client.opener, "open", side_effect=_open_429_then_ok), mock.patch("radar.config.time.sleep") as mock_sleep:
            raw429, _ = client.get_bytes("https://api.github.com/rate")
            self.assertEqual(raw429, b"ok429")
            self.assertEqual(calls_429["n"], 2)
            mock_sleep.assert_called_once_with(5.0)

        # 5. Transient network errors (TimeoutError, ConnectionResetError) retry and succeed
        calls_net = {"n": 0}

        def _open_net_then_ok(req: object, timeout: int = 25) -> _FakeResp:
            calls_net["n"] += 1
            if calls_net["n"] == 1:
                raise TimeoutError("timed out")
            if calls_net["n"] == 2:
                raise ConnectionResetError("reset by peer")
            return _FakeResp(b"recovered")

        with mock.patch.object(client.opener, "open", side_effect=_open_net_then_ok), mock.patch("radar.config.time.sleep") as mock_sleep:
            raw, _ = client.get_bytes("https://example.com/net")
            self.assertEqual(raw, b"recovered")
            self.assertEqual(calls_net["n"], 3)
            self.assertEqual(mock_sleep.call_count, 2)

    def test_github_radar_spam_filtering(self) -> None:
        spam_repos = [
            {
                "id": 1,
                "full_name": "Stackcommitsoft/blender-4-3",
                "html_url": "https://github.com/Stackcommitsoft/blender-4-3",
                "description": "Blender 4.3 with 3D Gaussian Splatting support",
                "topics": ["3dgs", "gaussian-splatting"],
                "language": None,
                "license": None,
                "stargazers_count": 45,
            },
            {
                "id": 2,
                "full_name": "kgomez4734/sidefx-houdini-20-5",
                "html_url": "https://github.com/kgomez4734/sidefx-houdini-20-5",
                "description": "SideFX Houdini 20.5 3DGS workflow",
                "topics": ["3dgs"],
                "language": None,
                "license": None,
                "stargazers_count": 32,
            },
            {
                "id": 3,
                "full_name": "seo-spam/adobe-photoshop-2026",
                "html_url": "https://github.com/seo-spam/adobe-photoshop-2026",
                "description": "Photoshop plugin with Gaussian Splatting",
                "topics": ["3dgs"],
                "language": "Python",
                "license": {"spdx_id": "MIT"},
                "stargazers_count": 20,
            },
            {
                "id": 4,
                "full_name": "empty-spam/mystery-bundle",
                "html_url": "https://github.com/empty-spam/mystery-bundle",
                "description": "Awesome 3D scene toolkit",
                "topics": ["3dgs"],
                "language": None,
                "license": None,
                "stargazers_count": 25,
            },
        ]
        legit_repos = [
            {
                "id": 101,
                "full_name": "acme/QuasiRay",
                "html_url": "https://github.com/acme/QuasiRay",
                "description": "Ray-traced 3D Gaussian Splatting renderer in CUDA",
                "topics": ["3dgs", "gaussian-splatting"],
                "language": "C++",
                "license": {"spdx_id": "MIT"},
                "stargazers_count": 60,
            },
            {
                "id": 102,
                "full_name": "acme/unsplat",
                "html_url": "https://github.com/acme/unsplat",
                "description": "Fast WebGPU 3DGS viewer and splat inspector",
                "topics": ["3dgs", "webgpu"],
                "language": "TypeScript",
                "license": {"spdx_id": "Apache-2.0"},
                "stargazers_count": 40,
            },
            {
                "id": 103,
                "full_name": "researcher/awesome-3dgs-papers",
                "html_url": "https://github.com/researcher/awesome-3dgs-papers",
                "description": "Curated 3D Gaussian Splatting papers and code",
                "topics": ["3dgs"],
                "language": None,
                "license": None,
                "stargazers_count": 50,
            },
        ]

        for repo in spam_repos:
            blocked, _ = is_spam_github_repo(repo, self.cfg)
            self.assertTrue(blocked, f"Spam repo should be blocked: {repo['full_name']}")
        for repo in legit_repos:
            blocked, reason = is_spam_github_repo(repo, self.cfg)
            self.assertFalse(blocked, f"Legit repo should pass: {repo['full_name']} ({reason})")

        now = datetime(2026, 12, 21, 2, 0, 0, tzinfo=timezone.utc)
        cfg_copy = copy.deepcopy(self.cfg)
        cfg_copy.sources["github"]["radar"]["queries"] = ['"gaussian splatting" in:name,description,readme']

        class _FakeRadarClient:
            def github_headers(self) -> dict[str, str]:
                return {}

            def get_json(self, _url: str, **_kwargs: object) -> tuple[dict, dict]:
                return {"incomplete_results": False, "items": spam_repos + legit_repos}, {}

        with tempfile.TemporaryDirectory() as tmp:
            cursors = CursorStore.load(Path(tmp) / "cursors.json")
            items, info = collect_github_radar(_FakeRadarClient(), cfg_copy, cursors, now=now)  # type: ignore[arg-type]
            self.assertEqual(info["status"], "ok")
            kept = {it["repo"] for it in items}
            self.assertEqual(kept, {"acme/QuasiRay", "acme/unsplat", "researcher/awesome-3dgs-papers"})

    def test_threejs_pr_keywords_and_github_pr_pagination(self) -> None:
        gh_cfg = self.cfg.sources["github"]
        three_cfg = next(r for r in gh_cfg["repos"] if r["repo"] == "mrdoob/three.js")
        self.assertEqual(three_cfg["pr_keywords"], ["splat", "gaussian", "webxr", "batchedmesh"])
        self.assertNotIn("webgpu", three_cfg["pr_keywords"])

        # Bare WebGPU baking/example PR should be filtered out on three.js
        ok_webgpu, _ = is_nontrivial_pr(
            {"user": {"login": "dev"}, "title": "WebGPU: Add lightmap baking example"},
            three_cfg,
            gh_cfg,
        )
        self.assertFalse(ok_webgpu)
        ok_batched, _ = is_nontrivial_pr(
            {"user": {"login": "dev"}, "title": "BatchedMesh: optimize draw range sorting"},
            three_cfg,
            gh_cfg,
        )
        self.assertTrue(ok_batched)

        # Pagination test: page 1 full (50 PRs), page 2 has target merged PR + cutoff PR -> stops before page 3
        now = datetime(2026, 12, 21, 2, 0, 0, tzinfo=timezone.utc)
        cfg_copy = copy.deepcopy(self.cfg)
        cfg_copy.sources["github"]["pr_per_page"] = 50
        cfg_copy.sources["github"]["pr_max_pages"] = 4
        cfg_copy.sources["github"]["repos"] = [
            {
                "repo": "mrdoob/three.js",
                "tier": "broad",
                "track_releases": False,
                "track_tags": False,
                "track_prs": True,
                "pr_keywords": ["splat", "gaussian", "webxr", "batchedmesh"],
                "projects": ["4dgs-spatial-platform"],
            }
        ]

        page1_prs = [
            {
                "number": 30000 + i,
                "title": f"WebGPU: unrelated example tweak #{i}",
                "body": "",
                "user": {"login": "dev"},
                "labels": [],
                "updated_at": "2026-12-20T20:00:00Z",
                "merged_at": "2026-12-20T19:00:00Z",
                "html_url": f"https://github.com/mrdoob/three.js/pull/{30000 + i}",
            }
            for i in range(50)
        ]
        page2_prs = [
            # Commented recently on an old merged PR -> must NOT trigger early stop
            {
                "number": 29999,
                "title": "WebXR: old PR with new comment",
                "body": "",
                "user": {"login": "dev"},
                "labels": [],
                "updated_at": "2026-12-20T15:00:00Z",
                "merged_at": "2026-11-01T10:00:00Z",
                "html_url": "https://github.com/mrdoob/three.js/pull/29999",
            },
            # Newly merged WebXR PR on page 2 -> MUST be collected!
            {
                "number": 29998,
                "title": "WebXR: add depth sensing projection fix",
                "body": "",
                "user": {"login": "dev"},
                "labels": [],
                "updated_at": "2026-12-20T12:00:00Z",
                "merged_at": "2026-12-20T11:30:00Z",
                "html_url": "https://github.com/mrdoob/three.js/pull/29998",
            },
            # Older than since -> triggers early stop so page 3 is never requested
            {
                "number": 29997,
                "title": "WebXR: older than watermark",
                "body": "",
                "user": {"login": "dev"},
                "labels": [],
                "updated_at": "2026-12-18T00:00:00Z",
                "merged_at": "2026-12-18T00:00:00Z",
                "html_url": "https://github.com/mrdoob/three.js/pull/29997",
            },
        ]

        requested_urls: list[str] = []

        class _FakeGhClient:
            def github_headers(self) -> dict[str, str]:
                return {}

            def get_json(self, url: str, **_kwargs: object) -> tuple[object, dict]:
                requested_urls.append(url)
                if url.endswith("/repos/mrdoob/three.js"):
                    return {"id": 576201, "license": {"spdx_id": "MIT"}}, {}
                if "page=1" in url:
                    return page1_prs, {}
                if "page=2" in url:
                    return page2_prs, {}
                raise AssertionError(f"Should have stopped before requesting: {url}")

        with tempfile.TemporaryDirectory() as tmp:
            cursors = CursorStore.load(Path(tmp) / "cursors.json")
            cursors.set_source_success("github_repo:mrdoob/three.js", watermark_utc="2026-12-20T02:00:00Z")
            items, info = collect_github_repos(_FakeGhClient(), cfg_copy, cursors, now=now)  # type: ignore[arg-type]
            self.assertEqual(info["status"], "ok")
            self.assertEqual([it["pr_number"] for it in items], [29998])
            pr_urls = [u for u in requested_urls if "/pulls?" in u]
            self.assertEqual(len(pr_urls), 2)
            self.assertIn("per_page=50&page=1", pr_urls[0])
            self.assertIn("per_page=50&page=2", pr_urls[1])

        # Verify pagination is strictly bounded at pr_max_pages (4) when all PRs stay newer than since
        seen_pages: list[str] = []

        class _BusyGhClient:
            def github_headers(self) -> dict[str, str]:
                return {}

            def get_json(self, url: str, **_kwargs: object) -> tuple[object, dict]:
                if url.endswith("/repos/mrdoob/three.js"):
                    return {"id": 576201, "license": {"spdx_id": "MIT"}}, {}
                seen_pages.append(url)
                page_idx = int(url.split("page=")[-1])
                return [
                    {
                        "number": 40000 + page_idx * 100 + i,
                        "title": f"Unrelated PR p{page_idx}-{i}",
                        "body": "",
                        "user": {"login": "dev"},
                        "labels": [],
                        "updated_at": "2026-12-20T22:00:00Z",
                        "merged_at": "2026-12-20T21:00:00Z",
                    }
                    for i in range(50)
                ], {}

        with tempfile.TemporaryDirectory() as tmp:
            cursors = CursorStore.load(Path(tmp) / "cursors.json")
            cursors.set_source_success("github_repo:mrdoob/three.js", watermark_utc="2026-12-20T02:00:00Z")
            _, info_busy = collect_github_repos(_BusyGhClient(), cfg_copy, cursors, now=now)  # type: ignore[arg-type]
            self.assertEqual(info_busy["status"], "ok")
            self.assertEqual(len(seen_pages), 4)


if __name__ == "__main__":
    unittest.main()
