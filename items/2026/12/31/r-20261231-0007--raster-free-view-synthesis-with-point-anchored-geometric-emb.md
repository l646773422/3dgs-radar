---
schema_version: 1
id: "r-20261231-0007"
title: "Raster-Free View Synthesis with Point-Anchored Geometric Embeddings"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["rendering-optimization", "sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.47825"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.47825"
arxiv_version: 1
aliases: ["arxiv:2612.47825"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Raster-Free View Synthesis with Point-Anchored Geometric Embeddings

- **ID**: `r-20261231-0007` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.47825
- **Code**: `none`

## One-Liner

RaViS 提出无光栅化视图合成：用 VGGT 等 GFM 估计几何构造点锚定几何嵌入引导 Transformer 注意力而非光栅化 3D 点，避免几何误差变成重影或空洞；仅用估计位姿在 RealEstate10K/DL3DV 超越前馈基线。

## Summary

摘要针对前馈 NVS 依赖把 GFM（VGGT 等）估计几何光栅化到目标视角、微小几何误差即变可见伪影（物体重叠副本、空洞）的问题，提出 RaViS：用 Transformer 直接合成目标视角，估计几何只用于告诉注意力图像 patch 的 3D 关系——点锚定几何嵌入把每个 patch 放在其估计 3D 点上，使注意力依赖相对 3D 位置与相机旋转；并注入 GFM 估计几何时已计算的潜特征。几何只引导注意力不被光栅化，因此误差不会复制成结构伪影。仅用 GFM 估计相机位姿即超过 RealEstate10K 与 DL3DV 上的前馈方法及零样本泛化，在 RealEstate10K 上超过同等规模且使用 GT 位姿的基线。仅摘要口径，未见代码链接。

## Project Applicability

- **3d-pipeline**: 无光栅化前馈 NVS 路线观察；点锚定几何嵌入对几何误差鲁棒，可作前馈重建后渲染分支参考，但非高斯表示、暂无代码。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：几何仅构造点锚定嵌入引导注意力而不光栅化，误差不会成为重叠副本/空洞等结构伪影
- 候选摘要：仅用 GFM 估计位姿在 RealEstate10K 超越同等规模 GT 位姿基线，DL3DV 与零样本亦优于前馈方法
