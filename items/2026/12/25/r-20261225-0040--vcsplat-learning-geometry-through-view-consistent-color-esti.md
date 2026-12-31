---
schema_version: 1
id: "r-20261225-0040"
title: "VCSplat: Learning Geometry through View-Consistent Color Estimation for Feed-Forward 3D Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.38456"
code_status: "released"
code_url: "https://github.com/LyLyTM/vcsplat-lab"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["arxiv:2612.38456", "github_repo_id:1515346783"]
related_ids: []
sources: ["radiancefields.com@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# VCSplat: Learning Geometry through View-Consistent Color Estimation for Feed-Forward 3D Gaussian Splatting

- **ID**: `r-20261225-0040` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.38456
- **Code**: https://github.com/LyLyTM/vcsplat-lab (`released`, license: `MIT`)

## One-Liner

VCSplat 针对 pose-free 前馈 3DGS 上下文视图重建反而不如未见视图的现象，用无参数可微最小二乘求解层从多上下文视图联合解高斯颜色（利用高斯渲染对颜色的线性），并反传学习几何；免重训提升现有 FF-3DGS 的 NVS PSNR。

## Summary

arXiv:2612.38456（Radiance Fields 2026-12-24 报道；Joonsik Nam 等）：前馈 3DGS（FF-3DGS）可从稀疏图一次前向重建 3D 场景，但 pose-free FF-3DGS 存在反直觉现象——重建场景对输入上下文视图的重建效果并不优于未见目标视图。VCSplat 提出在预测相机与几何的同时，通过一个无参数、可微的 solver 层恢复颜色：利用高斯渲染对颜色是线性的，该层以正则化最小二乘从多个上下文视图联合求解高斯颜色；对 solver 求导使模型在训练几何时考虑其对最能拟合上下文观测的颜色的影响。三个数据集实验在多数设置改善；该颜色 solver 可在不重新训练的情况下提升现有 FF-3DGS 模型的新视角 PSNR，而通过 solver 学习几何比仅对回归训练得到的几何应用 solver 收益更大；同时显著改善上下文视图重建保真度。未见代码链接。

## Project Applicability

- **3d-pipeline**: 对 pose-free 前馈 3DGS 的颜色/几何解耦训练提供了无需改网络即可提升已有模型 NVS 的线性求解器，适合作为 FF-3DGS 训练与后处理的可插拔改进；仅摘要与报道，未见代码与耗时。

## Verification & Evidence

- **Read Depth**: `abstract`
- Radiance Fields / arXiv:2612.38456: 指出 pose-free FF-3DGS 对输入上下文视图的重建常不优于未见目标视图；VCSplat 用无参数可微 solver 层以正则化最小二乘利用高斯渲染线性从多上下文视图联合解颜色，并反传通过 solver 学习几何。
- 摘要: 三个数据集多数设置改善；颜色 solver 不重训即可提升现有 FF-3DGS 模型 NVS PSNR，solver 引导学习的几何进一步增益，上下文视图重建保真度显著改善；未见代码链接。

## Updates

- **2026-12-31 [code_released]**: code_released：LyLyTM/vcsplat-lab 作为 2612.38456 实质代码登记（MIT，仅 4 代码文件，0 stars）；仓库规模很小，权重与完整训练代码待核，原条目维持 watchlist 3.9。 ([link](https://github.com/LyLyTM/vcsplat-lab))
