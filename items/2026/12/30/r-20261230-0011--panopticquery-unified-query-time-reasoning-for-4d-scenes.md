---
schema_version: 1
id: "r-20261230-0011"
title: "PanopticQuery: Unified Query-Time Reasoning for 4D Scenes"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "segmentation-editing", "benchmarks-datasets"]
url: "https://arxiv.org/abs/2604.05638"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2604.05638"
arxiv_version: 1
aliases: ["arxiv:2604.05638"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# PanopticQuery: Unified Query-Time Reasoning for 4D Scenes

- **ID**: `r-20261230-0011` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2604.05638
- **Code**: `none`

## One-Liner

PanopticQuery 在 4D 高斯场景上做查询时语言推理：聚合多视角/多帧 2D 语义预测并过滤不一致结果，经神经场优化提升为结构化 4D grounding，并发布 Panoptic-L4D 基准，在属性/动作/空间关系/多物体交互查询上达 SOTA。

## Summary

摘要针对 4D 动态场景自然语言查询需要跨空间、时间与视点的语义 grounding：PanopticQuery 基于 4DGS 高保真动态重建，引入多视角语义共识机制，在多个视点与时间帧上聚合 2D 语义预测，过滤不一致输出、强制几何一致性，并通过神经场优化把 2D 语义提升为结构化 4D grounding；同时提出 Panoptic-L4D 基准。实验称在复杂语言查询（属性、动作、空间关系、多物体交互）上取得新 SOTA。仅摘要口径，未见代码链接。

## Project Applicability

- **4dgs-spatial-platform**: 面向 4DGS 资产的自然语言查询与语义分层，可作为平台空间交互/检索能力的远期参考；依赖神经场优化与多视角 2D 语义，实时性未知。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：基于 4DGS 动态重建，多视角语义共识过滤不一致输出并神经场优化为 4D grounding
- 候选摘要：提出 Panoptic-L4D 基准，属性/动作/空间关系/多物体交互查询达 SOTA
