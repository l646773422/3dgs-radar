---
schema_version: 1
id: "r-20261227-0002"
title: "colmap/colmap PR #5410: Add camera parameter bounds to bundle adjustment"
kind: "pr"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.2
target_projects: ["3d-pipeline"]
tags: ["calibration", "reconstruction"]
url: "https://github.com/colmap/colmap/pull/5410"
code_status: "not_applicable"
code_url: null
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5410", "url:https://github.com/colmap/colmap/pull/5410"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-27"]
first_seen: "2026-12-27T05:39:52Z"
last_seen: "2026-12-27T05:39:52Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5410: Add camera parameter bounds to bundle adjustment

- **ID**: `r-20261227-0002` | **Kind**: `pr` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://github.com/colmap/colmap/pull/5410

## One-Liner

COLMAP PR #5410 为 BA 新增 camera_bounds（OFF/ON/AUTO），默认 AUTO 仅对 EUCM 等投影域敏感模型施加参数盒约束，消除 23/42 全局崩溃且对多项式/径向/鱼眼模型零减速。

## Summary

COLMAP PR #5410 将 #4683 的相机参数盒约束部分拆为独立 PR：新增 BundleAdjustmentCameraBoundsOptions camera_bounds（OFF/ON/AUTO，默认 AUTO）、Camera::ParamsBounds 与 pycolmap.Camera.params_bounds、BundleAdjustmentSummary::num_reprojection_observations 及 CLI 阈值选项。AUTO 仅对投影在参数域外可能失败的模型（当前为 EUCM，要求 alpha∈[0,1]、beta>0）启用 Ceres 盒约束与不对称中性缓冲墙（CameraParamBoundsBufferCostFunction），多项式、径向与鱼眼模型保持无约束且无减速；覆盖全部 19 个已注册相机模型的 CameraModelParamsBounds。EUCM 默认约束居中于针孔默认 (alpha=0, beta=1)：alpha∈[0, min(1, max_extra_param)]、beta∈[max(1e-6, 1-max_extra_param), 1+max_extra_param]，默认接受 beta∈(0,2.0]。同时对齐 HasBogusFocalLength 与 EUCM HasBogusExtraParams 的 IEEE-754 算术，确保被盒壁夹住的参数不会触发 bogus-intrinsics 过滤。PR 描述称与 #5411 组合后在 4 个 global_mapper 基准上消除 23/42 崩溃（ETH3D-13 22.39→51.23、ETH3D-Dist-13 0.00→38.59）。Deep 读取 diff 确认 bounds.h 线性缓冲残差代价、Ceres/Caspar 接入与单测。

## Project Applicability

- **3d-pipeline**: 为无标定手机/鱼眼采集提供更稳的 BA 内参域约束，AUTO 默认不拖慢现有透视/径向模型；升级 COLMAP 时建议在 EUCM/广角数据上回归 #5410+#5411 默认组合的重建成功率与 AUC。

## Verification & Evidence

- **Read Depth**: `deep`
- PR #5410 描述：新增 camera_bounds.mode=OFF/ON/AUTO（默认 AUTO），仅对投影域外可能失败的 EUCM 启用盒约束，多项式/径向/鱼眼模型保持无约束零减速，消除 23/42 全局崩溃。
- PR #5410 描述：为全部 19 个注册相机模型新增 CameraParamBounds/CameraModelParamsBounds、Camera::ParamsBounds 与 pycolmap.Camera.params_bounds，并新增 BundleAdjustmentSummary::num_reprojection_observations。
- PR #5410 描述：EUCM 约束居中于针孔 (alpha=0, beta=1)，alpha∈[0, min(1, max_extra_param)]、beta∈[max(1e-6, 1-max_extra_param), 1+max_extra_param]，默认接受 beta∈(0,2.0]。
- PR #5410 描述：对齐 HasBogusFocalLength 与 EUCM HasBogusExtraParams 的 IEEE-754 算术，避免被夹到盒壁的参数触发 bogus-intrinsics 过滤。
- Hydrated diff：新增 cost_functions/bounds.h（不对称中性缓冲的边界线性残差）与 bounds_test.cc，Ceres 接入盒约束、Caspar 侧忽略并警告，option_manager 暴露 bound_camera_params 等 CLI 选项。
