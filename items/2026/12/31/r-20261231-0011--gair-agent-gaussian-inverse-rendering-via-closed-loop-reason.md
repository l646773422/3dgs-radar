---
schema_version: 1
id: "r-20261231-0011"
title: "GaIR-Agent: Gaussian Inverse Rendering via Closed-Loop Reasoning and Physical Refinement"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "reconstruction"]
url: "https://arxiv.org/abs/2612.48566"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.48566"
arxiv_version: 1
aliases: ["arxiv:2612.48566"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# GaIR-Agent: Gaussian Inverse Rendering via Closed-Loop Reasoning and Physical Refinement

- **ID**: `r-20261231-0011` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.48566
- **Code**: `none`

## One-Liner

GaIR-Agent 是首个智能体式高斯逆向渲染框架：场景分析、评估与规划三个 Agent 闭环选择材质监督与拟合策略，配合光源校准的物理优化分离材质与光照，重打光更优且材质监督生成耗时降 85.6–90.2%。

## Summary

摘要提出 GaIR-Agent：针对 3D 高斯逆向渲染中光度拟合导致材质/光照耦合、稠密材质监督生成成本高的问题，用视觉推理耦合物理优化自适应调整监督与拟合。Scene Analysis Agent 初始化光照并按关联视角分组生成材质目标；Evaluator Agent 以显式评分规则诊断属性缺陷；Planner Agent 综合视觉证据、优化反馈与拟合先验为每轮选择组-属性监督与优化配置；Emitter-Aware Physical Optimization 经光源校准与场景相关光传输改进材质-光照分离。在 FIPT-Synthetic 与 NeuSky Synthetic 上重打光 PSNR/LPIPS/MAE 达 SOTA，相比对应非智能体管线室内外材质目标生成时间分别减少 85.6% 与 90.2%。仅摘要口径，无代码链接。

## Project Applicability

- **4dgs-spatial-platform**: 面向资产材质/光照编辑的逆向渲染智能体流程，可关注其闭环监督选择思路；与实时 Web 渲染管线无直接耦合。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：Scene Analysis/Evaluator/Planner 三个 Agent 闭环选择组-属性监督与物理优化配置，含光源校准
- 候选摘要：FIPT-Synthetic 与 NeuSky Synthetic 重打光达 SOTA，材质监督生成时间室内/室外降 85.6%/90.2%
