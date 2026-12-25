---
schema_version: 1
id: "r-20261225-0041"
title: "GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["4dgs-dynamic", "reconstruction"]
url: "https://arxiv.org/abs/2612.38685"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["arxiv:2612.38685"]
related_ids: []
sources: ["radiancefields.com@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# GoForward: Geometry- and Observation-Grounded Feed-Forward 4D Gaussian Reconstruction for Autonomous Driving

- **ID**: `r-20261225-0041` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.38685
- **Code**: `none`

## One-Liner

GoForward 用 3D 基础模型深度先验的 Geometry-Grounded Gaussian Head 锚定图元朝向/尺度/不透明度残差，并以 Observation-Guided Appearance Recovery 在查询时复用源视图贡献与门控残差混合；nuScenes/Waymo 上前馈重建与 NVS 达 SOTA 且零样本跨数据集泛化。

## Summary

arXiv:2612.38685（Radiance Fields 2026-12-24 报道；Rui Yang 等）：前馈 4DGS 可实现可扩展的驾驶场景重建，但无约束属性回归与低维外观压缩常导致表面覆盖不一致与高频细节模糊。GoForward 将几何锚定的高斯预测与查询时源观测复用耦合：Geometry-Grounded Gaussian Head（GeoHead）利用 3D 基础模型的深度先验，将图元朝向、尺度与不透明度残差锚定到局部表面几何与投影尺度，构建结构连贯的基础场景；Observation-Guided Appearance Recovery（ObsRec）在已观测端点选择性替换源贡献，并在新视角采用门控残差混合，在对应不可靠处保留基础渲染。在 nuScenes 与 Waymo 上，GoForward 在前馈场景重建与新视角合成均达 SOTA，并展现强零样本跨数据集泛化。未见代码链接。

## Project Applicability

- **3d-pipeline**: GeoHead 用 3D 基础模型深度先验约束高斯属性 + ObsRec 复用源视图观测的思路可参考到前馈动态/静态 3DGS 训练；场景为驾驶数据，需评估对手机视频与 Web 交付的迁移性。

## Verification & Evidence

- **Read Depth**: `abstract`
- Radiance Fields / arXiv:2612.38685: GeoHead 用 3D 基础模型深度先验把图元朝向、尺度与不透明度残差锚定到局部表面几何与投影尺度；ObsRec 在已观测端点替换源贡献并对新视角做门控残差混合。
- 摘要: nuScenes 与 Waymo 上前馈场景重建与 NVS 均达 SOTA，并具强零样本跨数据集泛化；未见代码链接。
