---
schema_version: 1
id: "r-20261231-0014"
title: "CoSplat: Complementary Surface Geometry Learning for Generalizable Surface Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "sfm-pose-free"]
url: "https://arxiv.org/abs/2612.48844"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.48844"
arxiv_version: 1
aliases: ["arxiv:2612.48844"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# CoSplat: Complementary Surface Geometry Learning for Generalizable Surface Reconstruction

- **ID**: `r-20261231-0014` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.48844
- **Code**: `none`

## One-Liner

CoSplat 面向稀疏视角前馈 2DGS 表面重建：用几何校准法线监督约束片元朝向、并以置信度引导切平面深度传播配合多视角几何证据验证，DTU 表面精度达前馈高斯方法 SOTA 且零样本跨数据集泛化更强。

## Summary

摘要针对前馈高斯泼溅在稀疏视图表面重建中渲染驱动监督导致图元几何歧义（不同图元配置借外观参数补偿得到相似渲染）的问题，提出前馈 2DGS 框架 CoSplat：Geometry-Calibrated Normal Supervision 直接正则图元朝向以缓解几何-外观补偿造成的漂移；由于局部法线约束不足以从稀疏视角恢复全局一致几何，进一步提出 Confidence-Guided Tangent-Plane Depth Propagation，把可靠局部朝向转为表面对齐深度假设并用多视角几何证据验证。DTU 上在前馈高斯方法中表面重建精度 SOTA 且保持高效推理，DTU/BlendedMVS/ETH3D 零样本评估显示强跨数据集泛化。仅摘要口径，未见代码链接。

## Project Applicability

- **3d-pipeline**: 前馈 2DGS 几何歧义与表面重建方向参考；法线监督 + 切平面深度传播可迁移到稀疏输入网格/表面后处理评估，暂无代码。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：Geometry-Calibrated Normal Supervision 正则图元朝向；Confidence-Guided Tangent-Plane Depth Propagation 验证深度假设
- 候选摘要：DTU 前馈高斯表面重建 SOTA，零样本 DTU/BlendedMVS/ETH3D 泛化
