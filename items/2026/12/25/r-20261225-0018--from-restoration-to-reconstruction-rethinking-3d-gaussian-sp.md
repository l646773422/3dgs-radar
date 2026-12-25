---
schema_version: 1
id: "r-20261225-0018"
title: "From Restoration to Reconstruction: Rethinking 3D Gaussian Splatting for Underwater Scenes"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["filtering-denoising", "relighting-appearance", "reconstruction"]
url: "https://arxiv.org/abs/2509.17789"
code_status: "released"
code_url: "https://github.com/edhuang1/R-Splatting"
license: null
venue: null
arxiv_id: "2509.17789"
arxiv_version: 1
aliases: ["arxiv:2509.17789"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# From Restoration to Reconstruction: Rethinking 3D Gaussian Splatting for Underwater Scenes

- **ID**: `r-20261225-0018` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2509.17789
- **Code**: https://github.com/edhuang1/R-Splatting (`released`, license: `unknown`)

## One-Liner

R-Splatting 把多个 2D 水下复原模型的差异视为互补介质观测，用视角共享神经场分解 SH 颜色适配与 3D Beer-Lambert 传输，并以跨视角不透明度梯度冲突校准逐高斯可靠性去除浮絮。

## Summary

arXiv:2509.17789（cs.CV；本次 replace 公告）面向水下 3D 重建的波长选择吸收、散射与焦散问题，提出 Restoration Splatting（R-Splatting）：将多个 2D 水下图像复原（UIR）模型间的分歧从冲突目标转为同一 raw 锚定 3D 高斯场景的互补介质观测。为无需 2D 预训练 backbone 或逐帧神经延迟地利用多 UIR 先验，提出 View-Shared Neural Field（VSNF），把内在球谐颜色适配与 3D Beer-Lambert 传输分解到视图不变外观空间，每个介质状态缓存调制参数以实时渲染 raw/复原/参考引导水域。并引入 Per-Gaussian Stochastic Opacity（PGSO），由跨视角不透明度梯度符号冲突与射线深度方差正则校准逐高斯可靠性，无需全局不透明度重置即可去除 floaters、保留珊瑚细节。在 SeaThru-NeRF 与自建六场景 360° BlueCoral3D 上，BlueCoral3D 稀疏深度误差较 3DGS 降 35%（0.045→0.029），缓存渲染 218 FPS。代码与数据见 github.com/edhuang1/R-Splatting。

## Project Applicability

- **3d-pipeline**: 水下专属问题强，但 PGSO 的跨视角梯度冲突去 floaters + 深度方差正则，以及「多 2D 复原先验作为互补观测」思路可迁移到普通场景的 floater/噪声清理；代码已开源。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2509.17789`): R-Splatting 以 View-Shared Neural Field 将 SH 颜色适配与 3D Beer-Lambert 传输分解到视图不变外观空间，并用 Per-Gaussian Stochastic Opacity 由跨视角不透明度梯度冲突与深度方差校准逐高斯可靠性去除 floaters。
- arXiv 摘要: BlueCoral3D 稀疏深度误差较 3DGS 降 35%（0.045→0.029），缓存渲染 218 FPS；代码与数据 github.com/edhuang1/R-Splatting；本次为 replace 公告。
