---
schema_version: 1
id: "r-20261231-0005"
title: "MoSt-GS: Physics-Based Monocular Reconstruction of Motion and Internal Stress with Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.5
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "physics-interaction"]
url: "https://arxiv.org/abs/2612.47768"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.47768"
arxiv_version: 1
aliases: ["arxiv:2612.47768"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# MoSt-GS: Physics-Based Monocular Reconstruction of Motion and Internal Stress with Gaussian Splatting

- **ID**: `r-20261231-0005` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.47768
- **Code**: `none`

## One-Liner

MoSt-GS 从单目运动相机视频做物理化重建：把视觉高斯绑定到参考空间材料点，用可微物理联合精化初始几何、速度、外观，并由本构律无监督推出内部应力，可作 Isaac Sim 中可交互数字孪生。

## Summary

摘要提出面向单目移动相机的 MoSt-GS：将视觉高斯绑定到参考空间中独立采样的体材料点，用自适应重采样容纳几何修正，用同一变形梯度同时驱动高斯输运与通过本构律确定内部应力（无需应力监督）。实验称在渲染质量、应力恢复与几何精度上达 SOTA，重建物体可作物理交互数字孪生支持 Isaac Sim 中的机器人交互。属物理仿真/机器人方向，仅摘要口径。

## Project Applicability

- **4dgs-spatial-platform**: 物理交互 4D 高斯仿真参考；与 Web 实时渲染与格式管线距离较远，暂观察。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：视觉高斯绑定参考空间体积材料点，自适应重采样，可微物理联合精化初始几何/速度/外观
- 候选摘要：变形梯度驱动高斯输运并据本构律推得内部应力；重建物体可在 Isaac Sim 中交互
