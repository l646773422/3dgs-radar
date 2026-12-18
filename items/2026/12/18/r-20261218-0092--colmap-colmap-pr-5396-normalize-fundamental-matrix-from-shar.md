---
schema_version: 1
id: "r-20261218-0092"
title: "colmap/colmap PR #5396: Normalize fundamental matrix from shared/one-sided focal two-view estimation"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5396"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5396"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5396", "url:https://github.com/colmap/colmap/pull/5396"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap PR #5396: Normalize fundamental matrix from shared/one-sided focal two-view estimation

- **ID**: `r-20261218-0092` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5396
- **Code**: https://github.com/colmap/colmap/pull/5396 (`released`, license: `NOASSERTION`)

## One-Liner

colmap/colmap PR #5396 修复未知焦距双视角几何估计中极小焦距导致的 `K.inverse()` 溢出与基础矩阵 F 爆炸问题。

## Summary

针对近平行光轴等焦距不可辨识场景，PR 在焦距 f < 1 时齐次缩放逆内参矩阵并将输出基础矩阵 F 溢出安全地归一化为单位 Frobenius 范数，同时保护精修阶段的 `std::exp` 防止下溢或非有限值。

## Project Applicability

- **3d-pipeline**: 提升无先验内参的消费级手机视频在做 COLMAP 初始两视图标定时的数值稳健性。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #5396 描述：齐次缩放 `diag(1,1,f)` 并安全归一化 F，补充极端焦距（1e-200/1e200）及平行光轴回归测试。
