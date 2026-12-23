---
schema_version: 1
id: "r-20261223-0024"
title: "metalsplat v0.4.0: Apple Silicon 3DGS/2DGS Rasterizer 3.5-4.6x Faster Training Steps, Adds Swappable MCMC/FastGS Densification"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "pruning-distillation", "ecosystem-tooling"]
url: "https://radiancefields.com/metalsplat-v0-4-0-speeds-up-splat-training-on-apple-silicon"
code_status: "released"
code_url: "https://github.com/tchauffi/metalsplat"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/metalsplat-v0-4-0-speeds-up-splat-training-on-apple-silicon"]
related_ids: []
sources: ["radiancefields.com@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# metalsplat v0.4.0: Apple Silicon 3DGS/2DGS Rasterizer 3.5-4.6x Faster Training Steps, Adds Swappable MCMC/FastGS Densification

- **ID**: `r-20261223-0024` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/metalsplat-v0-4-0-speeds-up-splat-training-on-apple-silicon
- **Code**: https://github.com/tchauffi/metalsplat (`released`, license: `MIT`)

## One-Liner

metalsplat v0.4.0（MIT）将 Apple Silicon 上 3DGS/2DGS 训练步提速 3.5–4.6×，并新增可切换 MCMC/FastGS 稠密化策略。

## Summary

Radiance Fields 报道（Dec 22）：Thibaut Chauffier 发布 MIT 许可的 metalsplat v0.4.0（仍标记 Alpha），这是在 PyTorch MPS 后端以手写 Metal 内核实现的 gsplat 风格可微光栅化器，支持 3DGS/2DGS。作者在 M3 Pro 上测得训练步较 v0.3.0 快 3.5–4.6×、同模型渲染快 1.5×：lego 245k 高斯 800×800 单步 65.6→16.6 ms，渲染 124→185 fps；30k 步 lego 训练 8 分钟达 35.5 dB PSNR。加速来自把 SSIM 与 SparseAdam 融合为 Metal 内核、在 Metal 内计算球谐颜色与缩放/旋转激活、tile 分箱仅覆盖椭圆相交 tile（lego 减少 21% 高斯-tile 对）。稠密化改为可切换策略 metalsplat.strategy（Default/MCMC/FastGS）；FastGS 在 lego 把模型从 243k 降到 70k 高斯、训练 11.1→6.1 分钟，PSNR 35.52→34.62。要求 Apple Silicon 与 Python 3.12+，修复 MPS 上 SparseAdam 每步约 1.5 MB 主机内存泄漏。

## Project Applicability

- **3d-pipeline**: 若管线需要在 Apple Silicon 上做边缘端训练/快速迭代，其 Metal 融合内核与可切换 MCMC/FastGS 稠密化实现可作参考；FastGS 压缩高斯的权衡（数量降 3.5×、PSNR 降 0.9 dB）值得对比现有压缩流程。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields (Dec 22, 2026): metalsplat v0.4.0（MIT，Alpha）为 Apple Silicon 上基于 PyTorch MPS 与手写 Metal 内核的 gsplat 风格可微光栅化器；M3 Pro 上训练步较 v0.3.0 快 3.5–4.6×、渲染快 1.5×。
- 报道: lego 单步 65.6→16.6 ms、渲染 124→185 fps，30k 步 lego 训练 8 分钟达 35.5 dB；新增可切换稠密化策略 Default/MCMC/FastGS，FastGS 在 lego 将高斯 243k→70k、训练 11.1→6.1 分钟（PSNR 35.52→34.62）。
- 报道: 权重/代码在 github.com/tchauffi/metalsplat release v0.4.0；SSIM 与 SparseAdam 融合为 Metal 内核，tile 分箱减少 21% 高斯-tile 对，修复 MPS SparseAdam 每步约 1.5 MB 主机内存泄漏；要求 Apple Silicon 与 Python 3.12+。
