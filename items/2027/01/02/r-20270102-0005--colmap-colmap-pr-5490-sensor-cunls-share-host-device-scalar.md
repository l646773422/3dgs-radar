---
schema_version: 1
id: "r-20270102-0005"
title: "colmap/colmap PR #5490: sensor/cuNLS: Share host/device scalar camera projection kernels"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5490"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5490"
license: "BSD-3-Clause"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5490", "url:https://github.com/colmap/colmap/pull/5490"]
related_ids: []
sources: ["github_repo:colmap/colmap@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5490: sensor/cuNLS: Share host/device scalar camera projection kernels

- **ID**: `r-20270102-0005` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5490
- **Code**: https://github.com/colmap/colmap/pull/5490 (`released`, license: `BSD-3-Clause`)

## One-Liner

COLMAP 已合并 PR #5490 将 19 种相机模型的标量投影与解析雅可比抽为 host/device 共用核，统一 FP32 数值边界处理并删除 cuNLS 求解器中约 500 行重复代码。

## Summary

COLMAP PR #5490（cuNLS 栈第 4 部分）：把 19 种相机模型的标量投影与解析雅可比从 sensor jacobian.h 提取为依赖极少的 projection_kernels.h，标注 __host__ __device__，统一处理鱼眼近光轴泰勒展开、FOV 小角度相消、Division/FullOpenCV/EUCM/Equirectangular 极点与分母保护；原 jacobian.h 改为薄封装，cuNLS 求解器删除约 500 行重复数学，并在 CPU 上用 ceres::Jet 对 double/float 双精度实例校验。已合并入上游。

## Project Applicability

- **3d-pipeline**: cuNLS 栈的共用基础设施重构，随上游升级获得，无需单独跟进。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 摘要：19 种相机模型投影/雅可比抽到共用 projection_kernels.h，处理 FP32 鱼眼/FOV 等数值边界，cuNLS 求解器删约 500 行重复代码
- PR 状态查询：colmap/colmap #5490 已 MERGED
