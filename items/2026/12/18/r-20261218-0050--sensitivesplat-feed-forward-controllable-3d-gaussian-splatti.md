---
schema_version: 1
id: "r-20261218-0050"
title: "SensitiveSplat: Feed-Forward Controllable 3D Gaussian Splatting via Rendering Sensitivity and Self Distillation"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["pruning-distillation", "rendering-optimization", "reconstruction"]
url: "https://arxiv.org/abs/2612.21270"
code_status: "none"
code_url: null
license: null
venue: "AAAI 2027"
arxiv_id: "2612.21270"
arxiv_version: 1
aliases: ["arxiv:2612.21270"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# SensitiveSplat: Feed-Forward Controllable 3D Gaussian Splatting via Rendering Sensitivity and Self Distillation

- **ID**: `r-20261218-0050` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.21270
- **Code**: `none`
- **Venue**: AAAI 2027

## One-Liner

AAAI 2027 论文，提出渲染敏感度评分（RSS）与自蒸馏机制 SensitiveSplat，免逐场景优化即可连续调节前馈 3DGS 原语预算（+3 dB PSNR / 2.4x 渲染加速）。

## Summary

针对前馈 3DGS 原语数随输入帧线性膨胀的问题，SensitiveSplat 提出渲染感知的重要性指标 Rendering Sensitivity Score (RSS) 指导原则性剪枝，并配合自蒸馏在紧凑表示下保真几何与视觉细节。在多数据集与剪枝率下较基线最高提升 3 dB PSNR 并实现 2.4x 渲染加速，且 RSS 可作为通用排序信号免重训增强现有前馈主干。

## Project Applicability

- **3d-pipeline**: 免逐场景优化的可控剪枝与自蒸馏，非常适合移动多帧前馈重建后直出端侧预算模型。
- **4dgs-spatial-platform**: 2.4x 渲染提速与连续原语预算控制可平滑适配不同档位移动/头显 GPU。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：RSS 渲染敏感度评分 + 自蒸馏，最高 +3 dB PSNR、2.4x 渲染提速，且可免重训用于现有前馈主干。
