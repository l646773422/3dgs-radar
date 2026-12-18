---
schema_version: 1
id: "r-20261218-0034"
title: "PivotSplat: Geometrically Accurate Feed-Forward Gaussian Splatting from Dense Views"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["sfm-pose-free", "reconstruction", "pruning-distillation"]
url: "https://arxiv.org/abs/2612.23577"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.23577"
arxiv_version: 1
aliases: ["arxiv:2612.23577"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# PivotSplat: Geometrically Accurate Feed-Forward Gaussian Splatting from Dense Views

- **ID**: `r-20261218-0034` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.23577
- **Code**: `none`

## One-Liner

面向密集无位姿图像的前馈 3DGS 框架 PivotSplat，通过免训练 3D Token 合并让原语数量随场景内容而非帧数自适应增长。

## Summary

PivotSplat 基于冻结视觉基础模型预测相机、深度与 patch token 并反投影至 3D，再使用免训练相似度 3D token 合并去除多视角冗余，配合几何-外观解耦解码器与随机实体体渲染深度监督，仅需 112.6M 可训练参数和 60 GPU 小时即在 Replica、TUM、DL3DV 上超越现有前馈 RGB-D 新视角合成方法，同时有效控制原语总数与显存。

## Project Applicability

- **3d-pipeline**: 直击手机多帧视频无位姿前馈 3DGS 原语爆炸痛点，训练成本可控。
- **4dgs-spatial-platform**: 自适应合并冗余高斯有助于直接产出低原语数、适配 Web 端加载的紧凑场景。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：免训练 3D token 合并抑制密集视角冗余原语，仅 112.6M 可训练参数在 Replica/TUM/DL3DV 取得 SOTA。
