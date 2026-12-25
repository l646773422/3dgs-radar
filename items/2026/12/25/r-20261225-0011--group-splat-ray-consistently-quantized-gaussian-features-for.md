---
schema_version: 1
id: "r-20261225-0011"
title: "Group-Splat: Ray-Consistently Quantized Gaussian Features for 3D Scene Segmentation"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.5
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["segmentation-editing", "reconstruction"]
url: "https://arxiv.org/abs/2612.41358"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.41358"
arxiv_version: 1
aliases: ["arxiv:2612.41358"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Group-Splat: Ray-Consistently Quantized Gaussian Features for 3D Scene Segmentation

- **ID**: `r-20261225-0011` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.41358
- **Code**: `none`

## One-Liner

Group-Splat 将每个高斯特征向量量化到可学习码本最近原型（正交约束保留判别力），并鼓励沿射线高斯共享同组以缓解 α 混合导致的像素特征退化，在噪声伪标签下取得 SOTA 3D 分割。

## Summary

arXiv:2612.41358v1（cs.CV，2026-12-25）面向 3DGS 场景分割（给每个高斯附可学习特征向量，用 2D 零样本跟踪伪标签监督并提升到 3D）。作者指出伪标签跨视角不一致（遮挡、视角切换时同一物体 ID 不同），冲突监督使高斯特征难以收敛到单一实例；且 α-blending 在像素级将不同高斯特征加权聚合，产生判别力更弱的像素表示。Group-Splat 把每个高斯特征向量量化到可学习码本的最近原型，并加正交约束保留判别力，迫使高斯承诺单一分组而非中间表示；像素级则鼓励沿同一射线的高斯共享同组以减少渲染时的特征混合；最后用噪声鲁棒目标稳定对不完美伪标签的训练。实验称在噪声伪标签监督下达到 SOTA。未见代码链接。

## Project Applicability

- **3d-pipeline**: 可用于场景分割/编辑前处理与抗噪声伪标签的训练目标参考；仅摘要，无代码与实时耗时数据。
- **4dgs-spatial-platform**: 平台若做对象级选择/编辑（作用于整组高斯），这种码本量化 + 射线一致分组可减少伪标签噪声造成的分割碎片；关注是否开源与实时性。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.41358`): 将每个高斯特征向量量化到可学习码本最近原型并加正交约束，鼓励沿射线高斯共享同组以减少 α 混合导致的像素特征退化，并用噪声鲁棒目标稳定不完美伪标签训练。
- arXiv 摘要: 在噪声伪标签监督下取得 SOTA 3D 场景分割性能；未见代码链接。
