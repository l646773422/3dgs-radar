---
schema_version: 1
id: "r-20270102-0003"
title: "colmap/colmap PR #5495: cuNLS/Ceres: Share prior, bounds, seam-wrap, and Geman-McClure helpers"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5495"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5495"
license: "BSD-3-Clause"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5495", "url:https://github.com/colmap/colmap/pull/5495"]
related_ids: []
sources: ["github_repo:colmap/colmap@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5495: cuNLS/Ceres: Share prior, bounds, seam-wrap, and Geman-McClure helpers

- **ID**: `r-20270102-0003` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5495
- **Code**: https://github.com/colmap/colmap/pull/5495 (`released`, license: `BSD-3-Clause`)

## One-Liner

COLMAP 已合并 PR #5495 统一 Ceres 与 cuNLS 光束法平差重复逻辑：提取等距柱状接缝环绕、相机额外参数先验、参数边界与 Geman-McClure 损失核为共用实现，无新性能指标。

## Summary

COLMAP PR #5495（cuNLS/Ceres 共享先验、边界、接缝环绕与 Geman-McClure 辅助函数）：把两个 BA 后端重复的成本/先验/边界/损失逻辑收敛到共用头文件，包括投影核中的等距柱状水平接缝环绕、相机额外参数先验 ComputeCameraExtraParamPriors（含 SkewedPinhole 权重缩放与边界钳制）、ClampAndFreezeCameraParamBounds 及 host/device 共用 GemanMcClure 损失核；属代码整理，附 clang++ 语法检查与格式校验，无性能或精度数据。已合并入上游。

## Project Applicability

- **3d-pipeline**: 纯内部重构，对管线行为无直接影响；无需单独跟进。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 摘要：抽取 WrapEquirectangularHorizontalSeam、ComputeCameraExtraParamPriors、ClampAndFreezeCameraParamBounds 与 EvaluateGemanMcClureLoss 供 Ceres/cuNLS 共用
- PR 状态查询：colmap/colmap #5495 已 MERGED
