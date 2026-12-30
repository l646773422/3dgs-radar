---
schema_version: 1
id: "r-20261230-0014"
title: "Collaborative Multi-view Stereo and Three-dimensional Gaussian Splatting for Surface Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "benchmarks-datasets"]
url: "https://arxiv.org/abs/2608.18413"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2608.18413"
arxiv_version: 1
aliases: ["arxiv:2608.18413"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Collaborative Multi-view Stereo and Three-dimensional Gaussian Splatting for Surface Reconstruction

- **ID**: `r-20261230-0014` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2608.18413
- **Code**: `none`

## One-Liner

CoMVS-GS 将稠密多视角立体与 3DGS 协同：MVS 点云/法线初始化平面高斯，高斯渲染深度法线反过来周期性触发 PatchMatch 监督更新，最终经 Delaunay 图割转网格；DTU 平均 Chamfer 0.48 mm，UAV 子集较 PGSR 表面 Chamfer 降 32.5%、网格面数少 84%。

## Summary

摘要面向无人机影像表面重建，联合 MVS 与 3DGS 兼顾几何精度与网格复杂度：稠密 MVS 点与法线初始化表面对齐高斯；优化中高斯渲染深度与法线周期性初始化 PatchMatch 搜索，接受的立体深度反哺监督；最终融合渲染深度经 Delaunay 图割与网格细化转网格。DTU 15 个扫描平均 Chamfer 0.48 mm；两个真实 UAV 与一个合成航空子集上较平面高斯基线 PGSR 平均表面 Chamfer 降 32.5%、F-score@0.5 m 升 12.9%，共同评测区域内网格面数少 84.0%。仅摘要口径，未见代码链接。

## Project Applicability

- **3d-pipeline**: MVS 与 3DGS 相互监督及网格化后处理对测绘类重建有参考；UAV 场景为主，未见开源。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：MVS 点/法线初始化平面高斯，渲染深度法线周期触发 PatchMatch 搜索并反哺监督
- 候选摘要：DTU 平均 Chamfer 0.48 mm；UAV 子集较 PGSR 降 32.5% CD、F-score@0.5m 升 12.9%、面数少 84.0%
