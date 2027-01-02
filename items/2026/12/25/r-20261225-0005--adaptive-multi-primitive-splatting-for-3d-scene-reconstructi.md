---
schema_version: 1
id: "r-20261225-0005"
title: "Adaptive Multi-Primitive Splatting for 3D Scene Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization", "pruning-distillation"]
url: "https://arxiv.org/abs/2612.40857"
code_status: "placeholder"
code_url: "https://github.com/Vincentqyw/cv-arxiv-daily"
license: null
venue: null
arxiv_id: "2612.40857"
arxiv_version: 2
aliases: ["arxiv:2612.40857"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Adaptive Multi-Primitive Splatting for 3D Scene Reconstruction

- **ID**: `r-20261225-0005` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.40857
- **Code**: https://github.com/Vincentqyw/cv-arxiv-daily (`placeholder`, license: `unknown`)

## One-Liner

AMPS 在统一训练系统里按局部几何/外观信号自适应重分配 Gaussian/Beta/Triangle 图元，并用单遍光栅化器渲染所有类型；以更少图元匹配或超过 SOTA，核心是容量效率机制。

## Summary

arXiv:2612.40857v1（cs.CV/cs.GR，2026-12-25）指出现有 3DGS 在所有位置统一使用单一图元类型，无论局部内容是否需要都付出相同表示代价。AMPS 提出用局部几何与外观信号（specular、depth、visibility、edge）指导训练中图元类型的自适应重分配；统一光栅化器单遍渲染所有图元类型，并配异构 densification 与自适应容量预算。作者在多样室内外场景用 Gaussian、Beta、Triangle 三类图元评估，匹配或超过 SOTA 基线且使用更少图元，结论是自适应异构组合主要是一种容量效率机制：把图元路由到成本效益最高的位置优于全局固定单一类型。项目页 humansensinglab.github.io/amps/，未见代码链接。

## Project Applicability

- **3d-pipeline**: 异构图元与自适应容量分配对稀疏视角重建与边缘端图元预算有参考，但需要修改光栅化器支持 Beta/Triangle；若后续考虑 Web 端渲染需评估与现有 Gaussian-only 管线（gsplat/Spark）的兼容成本。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.40857`): AMPS 按局部几何/外观（specular、depth、visibility、edge）在训练中自适应重分配 Gaussian/Beta/Triangle 图元，统一光栅化器单遍渲染，配异构 densification 与自适应预算。
- arXiv 摘要: 在多样室内外场景匹配或超过 SOTA 且图元更少，作者将收益归因于容量效率；项目页 humansensinglab.github.io/amps/，未见代码链接。

## Updates

- **2027-01-02 [arxiv_revision]**: 里程碑：Adaptive Multi-Primitive Splatting for 3D Scene Reconstruction（2612.40857）更新至 arXiv v2；未深读修订内容，维持 watchlist 3.8。 ([link](https://arxiv.org/abs/2612.40857v2))
