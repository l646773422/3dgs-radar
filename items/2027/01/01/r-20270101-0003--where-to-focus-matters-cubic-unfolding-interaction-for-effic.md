---
schema_version: 1
id: "r-20270101-0003"
title: "Where to Focus Matters: Cubic Unfolding Interaction for Efficient Semi-Dense Feature Matching"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "deep"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.50547"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.50547"
arxiv_version: 1
aliases: ["arxiv:2612.50547"]
related_ids: []
sources: ["arxiv_rss@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Where to Focus Matters: Cubic Unfolding Interaction for Efficient Semi-Dense Feature Matching

- **ID**: `r-20270101-0003` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.50547
- **Code**: `none`

## One-Liner

USTC 等提出 CUPID：面向半稠密匹配的 Mamba 框架，以立方展开扫描构造四向跨图扫描、先验引导交互 Mamba 聚焦可匹配区域，并用仅训练期的 VGGT-Ω 特权上下文增强配对建模；MegaDepth 位姿 AUC@5/10/20 达 65.2/78.2/87.1。

## Summary

USTC 与 SWUST、MBZUAI 等提出 CUPID，一种无检测器半稠密特征匹配框架。针对注意力方法冗余与现有 Mamba 扫描缺少跨图关系建模的问题：Cubic Unfolding Scan 将参考图与目标图按水平/垂直四种相对方向拼接成以参考图为中心的四组展开布局，提供多样化成对关系扫描路径；Prior-guided Interaction Mamba Module 将区域先验注入状态传播，使有限交互容量集中到匹配相关区域而非背景；训练期使用 Privileged Multi-View Context Adaptation，从冻结的 VGGT-Ω 教师蒸馏多视图几何知识到成对匹配器，不增加推理成本。整体仍为 ConvNeXt V2 粗/细特征、粗匹配、两阶段细化到亚像素。实验称 MegaDepth 相对位姿估计 AUC@5°/10°/20° 为 65.2/78.2/87.1，较此前方法提升 1.1/0.8/0.6 点，并保持较好精度-效率折中；水合文本在方法部分截断，未见代码地址。

## Project Applicability

- **3d-pipeline**: SfM/前馈重建中的匹配环节参考：用冻结 VGGT 做训练期特权监督是可复用范式；但核心依赖 Mamba 工程栈，增益为 AUC 约 1 点，暂观察是否有开源实现。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 摘要：Cubic Unfolding Scan 构建参考中心跨图扫描路径，PIMM 引导状态传播至可匹配区域，PMVCA 使用冻结 VGGT-Ω 特权多视图上下文且无额外推理开销
- arXiv HTML 引言/实验：MegaDepth 相对位姿 AUC@5/10/20 达 65.2/78.2/87.1，较此前方法提升 1.1/0.8/0.6 点，保持有利精度-效率折中
- arXiv HTML 方法：ConvNeXt V2 提取粗/细特征，四种水平/垂直拼接布局形成参考中心跨图交互，粗匹配后两阶段细化至亚像素；未见代码链接
