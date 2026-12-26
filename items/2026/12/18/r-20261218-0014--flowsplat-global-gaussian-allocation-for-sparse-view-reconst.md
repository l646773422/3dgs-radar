---
schema_version: 1
id: "r-20261218-0014"
title: "FlowSplat: Global Gaussian Allocation for Sparse-View Reconstruction Using Normalizing Flows"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["reconstruction", "pruning-distillation", "sfm-pose-free"]
url: "https://arxiv.org/abs/2611.41893"
code_status: "none"
code_url: "https://github.com/Vincentqyw/cv-arxiv-daily"
license: null
venue: null
arxiv_id: "2611.41893"
arxiv_version: 2
aliases: ["arxiv:2611.41893"]
related_ids: []
sources: ["arxiv_rss@2026-12-18", "arxiv_rss@2026-12-19"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-26T05:38:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# FlowSplat: Global Gaussian Allocation for Sparse-View Reconstruction Using Normalizing Flows

- **ID**: `r-20261218-0014` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2611.41893
- **Code**: https://github.com/Vincentqyw/cv-arxiv-daily (`none`, license: `unknown`)

## One-Liner

通过归一化流建模连续 3D 分布实现前馈 3DGS 全局原语分配，单个模型即可在推理时按需调节高斯数量预算。

## Summary

针对前馈 3DGS 像素对齐预测或固定查询数难以控制原语预算的问题，FlowSplat 使用以场景为条件的归一化流（Normalizing Flows）从渲染损失端到端学习 3D 连续分布。采样与架构解耦后，单模型既能以更少原语达到 SOTA 质量，也能在不重训的前提下在推理时灵活调整高斯数量预算。

## Project Applicability

- **3d-pipeline**: 前馈重建与按端侧预算输出不同规模高斯资产的极佳范式。
- **4dgs-spatial-platform**: 推理时可调原语数量有助于直接匹配头显与移动端的 30k–150k 可见 splat 预算。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：归一化流建模 3D 连续分布解耦原语数量与网络架构，支持推理期任意预算采样。

## Updates

- **2026-12-26 [arxiv_revision]**: arXiv v2（2026-12-17）重传，摘要与既有记录一致，未见方法/实验/指标实质变更；仅补充项目页地址，维持 watchlist。 ([link](https://arxiv.org/abs/2611.41893v2))
