---
schema_version: 1
id: "r-20270101-0005"
title: "TRACE: High-Fidelity 3D Scene Editing via Tangible Reconstruction and Geometry-Aligned Contextual Video Masking"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["4dgs-spatial-platform"]
tags: ["segmentation-editing", "reconstruction"]
url: "https://arxiv.org/abs/2604.01207"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2604.01207"
arxiv_version: 1
aliases: ["arxiv:2604.01207"]
related_ids: []
sources: ["arxiv_rss@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# TRACE: High-Fidelity 3D Scene Editing via Tangible Reconstruction and Geometry-Aligned Contextual Video Masking

- **ID**: `r-20270101-0005` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2604.01207
- **Code**: `none`

## One-Liner

TRACE 提出网格引导的 3DGS 几何编辑框架：多视图 3D 锚点合成加由粗到细的网格-场景对齐（TGA），再以几何对齐上下文视频掩码（CVM）融合外观；单张 RTX Pro 6000 上每次编辑约 10 分钟，覆盖六类编辑与八个留出场景。

## Summary

TRACE 针对 3DGS 编辑偏重外观修改、难以保持结构完整的问题，提出网格引导的几何编辑框架：Multi-view 3D-Anchor Synthesis 在自建 MV-TRACE 数据上训练，生成与场景一致的几何对齐编辑锚点；Tangible Geometry Alignment 做由粗到细的显式网格与高斯场景配准；Contextual Video Masking 将投影后的 3D 锚点注入自回归视频扩散管线，协调外观并保持多视图一致，从而解耦几何锚定与外观调和。在八个留出场景、六类编辑上评估，单 RTX Pro 6000 每次编辑约 10 分钟。属离线扩散编辑，较偏 4DGS 空间平台的资产编辑参考，未水合全文。

## Project Applicability

- **4dgs-spatial-platform**: 3DGS 场景几何编辑的参考路线，但依赖视频扩散与 10 分钟级离线处理，离 Web/XR 实时交互较远，暂观察。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：TRACE 为网格引导 3DGS 编辑框架，TGA 做由粗到细网格-场景配准，CVM 将 3D 锚点注入自回归视频扩散协调外观
- 候选摘要：在 8 个留出场景、6 类编辑上评估，单张 RTX Pro 6000 约 10 分钟完成一次编辑
