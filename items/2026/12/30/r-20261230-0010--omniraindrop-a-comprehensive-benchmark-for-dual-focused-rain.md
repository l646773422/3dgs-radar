---
schema_version: 1
id: "r-20261230-0010"
title: "OmniRaindrop: A Comprehensive Benchmark for Dual-Focused Raindrop Removal under Day and Night Scenes"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.6
target_projects: ["3d-pipeline"]
tags: ["filtering-denoising", "benchmarks-datasets", "reconstruction"]
url: "https://arxiv.org/abs/2510.17719"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2510.17719"
arxiv_version: 1
aliases: ["arxiv:2510.17719"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# OmniRaindrop: A Comprehensive Benchmark for Dual-Focused Raindrop Removal under Day and Night Scenes

- **ID**: `r-20261230-0010` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2510.17719
- **Code**: `none`

## One-Liner

OmniRaindrop 同时评测 2D 雨滴去除与 3D 重建：含 15,186 对/三元组 2D 子集与 40 个真实日/夜场景 3,822 张多视角 3D 子集，并量化雨滴退化经位姿估计、点云初始化到 3DGS 优化的级联影响。

## Summary

摘要针对镜头附着雨滴造成户外退化、现有 2D 数据集忽视雨滴聚焦、夜间与 3D 重建影响的问题，构建 OmniRaindrop 真实数据集与基准，覆盖雨滴聚焦/背景聚焦与昼夜条件：2D 子集 15,186 对齐对/三元组，3D 子集 40 个真实场景（日/夜各半）共 3,822 张多视角图像，含空间对齐的雨滴聚焦、背景聚焦与无雨 GT；基准测试代表性恢复方法对位姿估计、点云初始化与 3DGS 优化的影响，发现雨滴聚焦场景明显更难且 2D 恢复与初始化误差会级联导致重建退化。支撑连续两届 NTIRE 2025/2026 挑战赛。仅摘要口径。

## Project Applicability

- **3d-pipeline**: 户外雨滴退化级联分析对手机采集预处理鲁棒性有参考；属特定退化数据集，非核心渲染或重建算法。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：2D 子集 15,186 对齐对/三元组，3D 子集 40 场景 3,822 张多视角图，日/夜各半
- 候选摘要：雨滴退化从 2D 恢复级联影响位姿估计、点云初始化与 3DGS 优化
