---
schema_version: 1
id: "r-20261218-0048"
title: "Better Starts, Better Splats: Rethinking Initialization during 3D Gaussian Densification"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["reconstruction"]
url: "https://arxiv.org/abs/2612.21400"
code_status: "released"
code_url: "https://github.com/qinqinzi779977/3DGS"
license: null
venue: null
arxiv_id: "2612.21400"
arxiv_version: 1
aliases: ["arxiv:2612.21400"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Better Starts, Better Splats: Rethinking Initialization during 3D Gaussian Densification

- **ID**: `r-20261218-0048` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.21400
- **Code**: https://github.com/qinqinzi779977/3DGS (`released`, license: `unknown`)

## One-Liner

重新审视 3DGS 致密化初始化冗余问题（代码已开源），通过邻域导航分离与 Adam 偏置校准在 13 个场景上超越 3DGS-MCMC。

## Summary

论文指出致密化新增高斯与原高斯中心重合时易受相同像素梯度主导而产生优化冗余。为此提出 Gaussian Navigator（沿邻域稀疏方向分离放置且保持质心不变）与 Update Calibrator（按每个新增/回收高斯自上次初始化以来的实际更新次数执行 Adam 偏置校准）。在 Mip-NeRF 360、Tanks & Temples 与 Deep Blending 上取得最高平均 PSNR，高亮度梯度细节区 RGB MSE 较 3DGS-MCMC 降 5.65%、较 3DGS 降 13.63%。

## Project Applicability

- **3d-pipeline**: 改动集中在致密化初始化与 Adam 步数校准，直接适用于 gsplat/3DGS-MCMC 训练质量提升，且已有开源实现。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：13 场景高梯度区域 RGB MSE 较 3DGS-MCMC 降 5.65%、较 3DGS 降 13.63%，并已发布源码。
