---
schema_version: 1
id: "r-20261230-0016"
title: "Structure-from-Motion by Looping a Feedforward Transformer"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.5
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction", "calibration"]
url: "https://arxiv.org/abs/2612.10865"
code_status: "released"
code_url: "https://facebookresearch.github.io/loopmap/"
license: null
venue: null
arxiv_id: "2612.10865"
arxiv_version: 1
aliases: ["arxiv:2612.10865"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Structure-from-Motion by Looping a Feedforward Transformer

- **ID**: `r-20261230-0016` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.10865
- **Code**: https://facebookresearch.github.io/loopmap/ (`released`, license: `unknown`)

## One-Liner

Meta Reality Labs/CMU 提出 LoopMap：把预训练前馈模型（VGGT-Ω）变成测试时循环潜空间优化器，迭代深度随视图图半径自适应增长，23 个数据集位姿与几何精度平均超越所有前馈与优化基线，并支持增量/分层/多会话 SfM，将开源权重与代码。

## Summary

论文先通过受控实验揭示前馈 3D 重建的退化根源：训练过的 Transformer 每层只把位姿信息传播约一跳（一步重叠视图），全局位姿所需深度随共视半径线性增长，固定深度网络无法覆盖；传统 SfM 能迭代优化。LoopMap 是架构无关的循环解析配方：图像只编码一次，反复把预训练模型的多视图聚合器应用于自身潜场景状态，每轮重新注入固定图像编码作锚点以避免纯潜状态重放的漂移，初始化保证迭代初始即复现预训练模型；训练用随机深度且仅对最后迭代回传梯度，保持单次前向记忆，测试时按潜状态变化自适应决定迭代次数。应用于 VGGT-Ω 后，在 23 个数据集的位姿与几何精度平均优于全部前馈与优化基线（含 COLMAP），困难视图图与长序列优势更大；训练仅 ≤128 视角却在数千帧场景保持准确，9 个 SLAM 基准全进前二；无需中间步骤监督即呈现迭代匹配/三角化/位姿图优化/BA 般的优化器行为，128 视角内 BA 不再提升其位姿，并能从扰动或部分重置的潜状态恢复；同一模型支持增量、分层与多会话 SfM，显著优于专门训练的 Solv3R。项目页称发布权重与代码。

## Project Applicability

- **3d-pipeline**: 对无标定多视角/长视频前馈重建高度相关：可把循环推理用于 VGGT-Ω 或自研前馈骨干，适配大场景、长序列与增量重建，减少对 COLMAP BA 的依赖；需确认权重/代码实际发布位置与显存/迭代预算，建议优先复现 128 视角内精度与自适应停止判据。

## Verification & Evidence

- **Read Depth**: `deep`
- 摘要/正文：前馈 Transformer 每层仅传播约一跳位姿，所需深度随视图图半径线性增长，导致困难视图图退化
- 方法：VGGT-Ω 图像编码一次，循环重放多视图聚合器并每轮重注入图像编码锚点；随机深度训练+末轮梯度，测试时自适应迭代
- 结果：23 个数据集平均超越全部前馈与优化基线；9 个 SLAM 基准全进前二；≤128 视角训练却在数千帧场景准确
- 属性：免专门训练支持增量/分层/多会话 SfM，显著优于 Solv3R；128 视角内 BA 不再提升位姿；项目页称发布权重与代码
