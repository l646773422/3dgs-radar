---
schema_version: 1
id: "r-20270102-0006"
title: "colmap/colmap PR #5488: cuNLS: Support two-block 12/16-param models, EUCM, and camera parameter bounds"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.1
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5488"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5488"
license: "BSD-3-Clause"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5488", "url:https://github.com/colmap/colmap/pull/5488"]
related_ids: []
sources: ["github_repo:colmap/colmap@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5488: cuNLS: Support two-block 12/16-param models, EUCM, and camera parameter bounds

- **ID**: `r-20270102-0006` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5488
- **Code**: https://github.com/colmap/colmap/pull/5488 (`released`, license: `BSD-3-Clause`)

## One-Liner

COLMAP 已合并 PR #5488 让 cuNLS 支持 12/16 参数双块相机模型（FULL_OPENCV、THIN_PRISM_FISHEYE、RAD_TAN_THIN_PRISM_FISHEYE、EUCM）与相机参数盒约束，补齐全部 19 种相机模型。

## Summary

COLMAP PR #5488（cuNLS 栈第 3 部分）：将 12/16 参数相机模型拆分为两个 9-DOF 状态块（每块 8 个有效参数槽）的 4-state 因子批次，为 FULL_OPENCV、THIN_PRISM_FISHEYE、RAD_TAN_THIN_PRISM_FISHEYE、EUCM 增加 CUDA 投影与解析雅可比，补齐全部 19 种 COLMAP 相机模型；相机有效参数掩码置于状态向量外，以 BoxBoundedStates 驱动增广拉格朗日与 Schur 补处理 camera_bounds。A100 上 19 种模型 cuNLS 运行 182 ms，bundle_adjustment_test 50/51 通过（仅 Caspar 跳过参数边界测试）。已合并入上游。

## Project Applicability

- **3d-pipeline**: cuNLS 覆盖手机常见畸变/鱼眼/超宽相机模型并提供参数边界约束，为启用 GPU BA 的必要前置；配合 #5492 可直接用于实际重建。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 摘要：双 9-DOF 状态块支持 12/16 参数模型与 EUCM，补齐 19 种相机模型；camera_bounds 走增广拉格朗日/Schur 补
- 候选 PR 摘要验证：A100 上 19 种相机模型 cuNLS 182 ms，bundle_adjustment_test 50/51 通过；PR #5488 已 MERGED
