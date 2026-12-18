---
schema_version: 1
id: "r-20261218-0057"
title: "Probabilistic Projection for Adaptive Camera Optimization in Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.18122"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.18122"
arxiv_version: 2
aliases: ["arxiv:2612.18122"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Probabilistic Projection for Adaptive Camera Optimization in Gaussian Splatting

- **ID**: `r-20261218-0057` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.18122
- **Code**: `none`

## One-Liner

提出概率投影框架 ProbProj，将相机位姿协方差传播至 2D 高斯投影形成自适应各向异性平滑，显著改善 VGGT 初始化与无 COLMAP 3DGS 位姿优化。

## Summary

当初始相机位姿误差较大时，投影高斯与观测图像错位会削弱光度梯度。ProbProj 为每台相机引入可学习的位姿分布，并将协方差传播到投影中心，边际化得到带幅值补偿的自适应各向异性模糊；误差大时自动扩大平滑以扩大收敛盆，对齐后自动收缩，无需手工调度。集成至 VGGT 初始化精修与无 COLMAP 增量重建三条管线后均提升相机精度与重建质量。

## Project Applicability

- **3d-pipeline**: 直接服务于 VGGT 粗位姿接入 3DGS 训练时的联合位姿精修，减少因初始位姿偏差导致的局部极小和重影。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：相机位姿分布协方差传播实现免调度自适应平滑，在 VGGT 初始化精修与无 COLMAP 管线上验证有效。
