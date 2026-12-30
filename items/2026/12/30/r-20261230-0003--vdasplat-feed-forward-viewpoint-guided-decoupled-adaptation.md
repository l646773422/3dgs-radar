---
schema_version: 1
id: "r-20261230-0003"
title: "VDASplat: Feed-Forward Viewpoint-Guided Decoupled Adaptation and Rendering"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.45778"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.45778"
arxiv_version: 1
aliases: ["arxiv:2612.45778"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# VDASplat: Feed-Forward Viewpoint-Guided Decoupled Adaptation and Rendering

- **ID**: `r-20261230-0003` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.45778
- **Code**: `none`

## One-Liner

VDASplat 让前馈 3D 基础模型在所有目标视角间共享一次适配：自适应多视角聚合 + 视角级高斯调制，无位姿输入下渲染质量超过需 GT 相机的前馈方法，DL3DV 16 视角全视角渲染 4.12 s（逐视角适配 22.28 s）。

## Summary

摘要指出冻结 3D 基础模型增加输入视角几乎不提升渲染质量，而逐视角适配成本与目标视角数成正比。VDASplat 通过 Adaptive Multi-Viewpoint Aggregation 让单个共享适配以全部目标视角为条件，再用 Viewpoint-wise Gaussian Modulation 仅解码一次高斯并为每个视角调整属性。DL3DV 与 Mip-NeRF 360 上，无位姿 VDASplat 渲染质量优于使用真值相机输入的前馈方法，并可泛化出训练域；DL3DV 16 输入视角下 4.12 s 渲染场景全部目标视角（逐视角适配 22.28 s）。仅摘要口径，未见代码链接。

## Project Applicability

- **3d-pipeline**: 视角引导的共享适配思路可用于前馈重建后的多视角渲染加速；未见开源。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：共享单次适配由 Adaptive Multi-Viewpoint Aggregation 条件化，Viewpoint-wise Gaussian Modulation 仅解码一次高斯
- 候选摘要：DL3DV 16 输入视角全目标视角 4.12 s，对比逐视角适配 22.28 s；位姿自由下优于 GT 相机前馈方法
