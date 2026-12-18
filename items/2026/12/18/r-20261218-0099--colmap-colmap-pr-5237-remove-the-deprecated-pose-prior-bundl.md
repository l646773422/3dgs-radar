---
schema_version: 1
id: "r-20261218-0099"
title: "colmap/colmap PR #5237: Remove the deprecated pose prior bundle adjuster API"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.6
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5237"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5237"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5237", "url:https://github.com/colmap/colmap/pull/5237"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap PR #5237: Remove the deprecated pose prior bundle adjuster API

- **ID**: `r-20261218-0099` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5237
- **Code**: https://github.com/colmap/colmap/pull/5237 (`released`, license: `NOASSERTION`)

## One-Liner

colmap/colmap PR #5237（破坏性变更）正式移除已废弃的 `CreatePosePriorBundleAdjuster` 及其 pycolmap 兼容垫片 API。

## Summary

彻底移除旧版 C++ 与 Python `pose_prior_bundle_adjuster` 接口及配置类，统一迁移至 `create_default[_ceres]_bundle_adjuster` 并通过 `options.pose_prior.use_position = true` 启用位置先验。

## Project Applicability

- **3d-pipeline**: 升级新版 COLMAP/pycolmap 时需注意将带 GPS/VIO 位置先验的 BA 调用迁移至统一默认接口。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #5237 描述：移除 C++/pycolmap 旧版 pose prior BA 接口，统一由默认 BundleAdjuster 承载。
