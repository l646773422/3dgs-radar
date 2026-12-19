---
schema_version: 1
id: "r-20261218-0003"
title: "Efficient Conversion of 3D PBR Meshes to a Relightable Triplane-Based 3D Gaussian Splatting Representation for Transmission"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "compression-formats"]
url: "https://arxiv.org/abs/2612.27441"
code_status: "none"
code_url: null
license: null
venue: "CVPR 2026 Workshops (AIGENS)"
arxiv_id: "2612.27441"
arxiv_version: 1
aliases: ["arxiv:2612.27441"]
related_ids: []
sources: ["arxiv_rss@2026-12-18", "arxiv_rss@2026-12-19"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-19T02:07:21Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Efficient Conversion of 3D PBR Meshes to a Relightable Triplane-Based 3D Gaussian Splatting Representation for Transmission

- **ID**: `r-20261218-0003` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.27441
- **Code**: `none`
- **Venue**: CVPR 2026 Workshops (AIGENS)

## One-Liner

CVPR 2026 Workshop 论文，将 PBR 网格直接监督转换为兼容视频传输的可重光照三平面 3DGS 表示。

## Summary

论文在三平面神经高斯基础上引入反照率、粗糙度与金属度等 BRDF 材质属性，并通过网格相交射线直接利用几何与 UV 材质纹理监督优化，避免昂贵的多视角多光照渲染重训流程。该方法比现有直接网格转 3DGS 方案更紧凑，有助于统一合成 PBR 资产与实拍 3DGS 资产的组合渲染与传输。

## Project Applicability

- **4dgs-spatial-platform**: 有助于舞台展示场景中合成 PBR 道具与实拍 3DGS 环境在同一可重光照管线下统一渲染与传输。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：直接基于 PBR 网格几何与 UV 纹理监督优化带 BRDF 属性的三平面 3DGS，兼容视频传输管线。
