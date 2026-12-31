---
schema_version: 1
id: "r-20261231-0016"
title: "From Coarse to Fine: Learnable Discrete Wavelet Transforms for Efficient 3D Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["3d-pipeline"]
tags: ["pruning-distillation", "rendering-optimization", "compression-formats"]
url: "https://arxiv.org/abs/2506.23042"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2506.23042"
arxiv_version: 1
aliases: ["arxiv:2506.23042"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# From Coarse to Fine: Learnable Discrete Wavelet Transforms for Efficient 3D Gaussian Splatting

- **ID**: `r-20261231-0016` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2506.23042
- **Code**: `none`

## One-Liner

AutoOpti3DGS 在训练输入前串联可学习离散小波变换（低通固定、高通零初始化 + 正交损失逐步激活细频），粗到细延迟冗余细高斯生成，仅一个滤波器学习率超参，可嵌入现有高效 3DGS 框架得到更稀疏场景。

## Summary

摘要提出训练期框架 AutoOpti3DGS（From Coarse to Fine: Learnable Discrete Wavelet Transforms for Efficient 3D Gaussian Splatting）：针对 3DGS 图元不断增长、占用内存与带宽的问题，把输入图像送入一串可学习前向/逆向离散小波变换，低通滤波器保持固定，高通滤波器可学习且零初始化，并以辅助正交损失逐步激活高频；该小波驱动的由粗到细过程延迟冗余细高斯形成，使 3DGS 先捕捉全局结构、必要时再细化细节。该工作仅需单一滤波器学习率超参，可与现有高效 3DGS 框架无缝集成，在不同设置下稳定产生更适合内存/存储受限硬件的更稀疏表示。仅摘要口径（arXiv replace），未见代码链接。

## Project Applicability

- **3d-pipeline**: 训练期抑制高斯冗余的轻量手段，与剪枝/蒸馏/导出压缩正交；单一超参、可嵌入现有框架的特点适合在手机重建管线里做 A/B 验证。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：输入串联可学习前向/逆向 DWT，高通零初始化 + 正交损失逐步激活细频，延迟冗余细高斯生成
- 候选摘要：仅一个滤波器学习率超参，可集成现有高效 3DGS 框架，产生更稀疏表示
