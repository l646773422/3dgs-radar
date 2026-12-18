---
schema_version: 1
id: "r-20261218-0093"
title: "colmap/colmap PR #5239: Regenerate Caspar kernels with patched SymForce"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.3
target_projects: ["3d-pipeline"]
tags: ["calibration", "reconstruction", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5239"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5239"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5239", "url:https://github.com/colmap/colmap/pull/5239"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap PR #5239: Regenerate Caspar kernels with patched SymForce

- **ID**: `r-20261218-0093` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5239
- **Code**: https://github.com/colmap/colmap/pull/5239 (`released`, license: `NOASSERTION`)

## One-Liner

colmap/colmap PR #5239 基于补丁版 SymForce 重新生成 Caspar GPU 光束法平差（BA）核函数，完善 CUDA 错误检查并削减约三分之一 f64 残差/雅可比运算量。

## Summary

启用动态共享内存、全面检查 CUDA kernel/CUB 调用错误（失败时抛出 `std::runtime_error` 而不再静默忽略）、修复 `FlushSumShared` warp 归约并移除 f64 中旧版组级 CSE 变通，使双精度 Caspar BA 算术量减少约 1/3。

## Project Applicability

- **3d-pipeline**: 若使用 COLMAP Caspar GPU BA 加速大规模手机视频光束平差，需注意 OOM 现会显式抛异常且 f64 性能与正确性均有提升。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #5239 描述：动态共享内存 + 全量 CUDA 错误校验 + f64 残差/雅可比算术量减少约 1/3。
