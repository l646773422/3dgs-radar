---
schema_version: 1
id: "r-20261231-0028"
title: "colmap/colmap PR #5471: PatchMatch: Rotate without reallocating so that workers can share a GPU (GPU perf)"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5471"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5471"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5471", "url:https://github.com/colmap/colmap/pull/5471"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5471: PatchMatch: Rotate without reallocating so that workers can share a GPU (GPU perf)

- **ID**: `r-20261231-0028` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5471
- **Code**: https://github.com/colmap/colmap/pull/5471 (`released`, license: `NOASSERTION`)

## One-Liner

COLMAP PR #5471 让 PatchMatchCuda::Rotate() 原地旋转不再重新分配显存，使 --PatchMatchStereo.gpu_index 多 worker 共享 GPU 时真正并行；RTX 4060 Laptop 4 worker 从 376 s（慢于单 worker 329 s）改善。

## Summary

COLMAP PR #5471：--PatchMatchStereo.gpu_index 0,0,0,0 启动 4 个 worker 共享一 GPU 时因 PatchMatchCuda::Rotate() 在每次旋转后重新分配显存等串行化，4 worker 在 RTX 4060 Laptop 上反而 376 s 慢于单 worker 329 s；PR 改为原地旋转不重分配让 worker 可共享 GPU。属 MVS 性能改进，仅 PR 摘要口径。

## Project Applicability

- **3d-pipeline**: 若管线用 COLMAP PatchMatchStereo 做稠密 MVS/深度监督，可受益于多 worker 共享单 GPU；对照评估多 worker 配置。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：Rotate() 重分配导致多 worker 串行（RTX 4060 Laptop 4 worker 376 s vs 单 worker 329 s），本 PR 改为原地旋转使 GPU 可共享
