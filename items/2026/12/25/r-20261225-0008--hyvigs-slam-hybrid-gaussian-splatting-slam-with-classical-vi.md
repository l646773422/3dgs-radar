---
schema_version: 1
id: "r-20261225-0008"
title: "HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "reconstruction", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.41122"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.41122"
arxiv_version: 1
aliases: ["arxiv:2612.41122"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# HyViGS-SLAM: Hybrid Gaussian Splatting SLAM with Classical Visual-Inertial Estimation and Geometric Foundation Model

- **ID**: `r-20261225-0008` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.41122
- **Code**: `none`

## One-Liner

HyViGS-SLAM 用经典视觉惯性估计实时位姿、几何基础模型前馈提供稠密几何先验，异步驱动增量高斯建图与批量扩展/解耦密度控制；ORI R03–R05 帧率较 VINGS-Mono/VIGS-SLAM 高 2.36–3.02 倍、峰值显存低 57.9–71.8%。

## Summary

arXiv:2612.41122v1（cs.RO，2026-12-25）提出混合 GS-SLAM 系统 HyViGS-SLAM：经典稀疏视觉惯性估计器提供实时位姿，几何基础模型（GFM）通过前馈推理提供稠密几何先验，两者异步；高斯建图器利用这些几何先验增量构建并优化地图。为提升建图效率，方法在 batch 级别组织高斯地图扩展与优化，并将密度控制与优化迭代次数解耦。多个真实数据集实验显示定位精度有竞争力、渲染质量高且计算与内存需求降低：在 ORI 序列 R03–R05 上帧率为 VINGS-Mono 与 VIGS-SLAM 报告值的 2.36–3.02 倍，峰值 GPU 显存降低 57.9%–71.8%。项目页 geneta2580.github.io/HyViGS-SLAM.io/（承诺开源），未见代码链接。

## Project Applicability

- **3d-pipeline**: 异步 VIO + GFM 几何先验 + 批量高斯扩展/解耦密度控制的组合对手机/单目 SLAM 前端的实时建图有参考；仅摘要，需关注承诺的开源代码与 ORI 之外泛化。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.41122`): 经典视觉惯性估计器实时给出位姿，几何基础模型前馈预测稠密几何先验，两者异步；高斯建图器增量构建并优化地图，batch 级扩展并解耦密度控制与迭代次数。
- arXiv 摘要: ORI 序列 R03–R05 上帧率为 VINGS-Mono 与 VIGS-SLAM 报告值的 2.36–3.02 倍，峰值 GPU 显存降低 57.9%–71.8%；项目页 geneta2580.github.io/HyViGS-SLAM.io/（承诺开源）。
