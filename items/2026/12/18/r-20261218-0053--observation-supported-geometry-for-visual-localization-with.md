---
schema_version: 1
id: "r-20261218-0053"
title: "Observation-Supported Geometry for Visual Localization with 3D Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["calibration", "reconstruction"]
url: "https://arxiv.org/abs/2612.19778"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.19778"
arxiv_version: 1
aliases: ["arxiv:2612.19778"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Observation-Supported Geometry for Visual Localization with 3D Gaussian Splatting

- **ID**: `r-20261218-0053` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.19778
- **Code**: `none`

## One-Liner

提出基于观测支撑几何的 3DGS 视觉定位框架 ObsGS-Loc，消除高斯中心与多视角特征位置偏移，在 7Scenes/12Scenes/Cambridge 创 SOTA。

## Summary

论文指出 α-blending 下高斯中心常偏离其关联多视角特征的实际 3D 支撑点，导致 2D-3D 定位偏差。ObsGS-Loc 依据高斯渲染贡献聚类训练视角特征观测构建持久地标图，并在位姿精修阶段结合 2D 特征度量调整与参考射线拟合，摆脱对渲染深度反投影的依赖。

## Project Applicability

- **3d-pipeline**: 适用于已有 3DGS 场景中新增视角或回环重定位时的相机位姿精修。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：按渲染贡献构建观测支撑 3D 地标并采用参考射线拟合精修位姿，在三个定位基准达 SOTA。
