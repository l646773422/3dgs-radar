---
schema_version: 1
id: "r-20261221-0004"
title: "BinCVER/Flash4DGS: Flash4DGS: Fast and Compact 4D Gaussian Splatting for Dynamic Scene Rendering (ICLR 2027)"
kind: "repo"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.5
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["4dgs-dynamic", "compression-formats", "rendering-optimization", "pruning-distillation"]
url: "https://github.com/BinCVER/Flash4DGS"
code_status: "released"
code_url: "https://github.com/BinCVER/Flash4DGS"
license: "3DGS Research License (non-commercial)"
venue: "ICLR 2027"
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1501395168", "url:https://github.com/BinCVER/Flash4DGS", "arxiv:2612.30011", "url:https://huggingface.co/papers/2612.30011"]
related_ids: []
sources: ["github_radar@2026-12-21", "github_radar@2026-12-21", "github_radar@2026-12-22", "github_radar@2026-12-23", "github_radar@2026-12-24", "github_radar@2026-12-25"]
first_seen: "2026-12-21T02:15:39Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# BinCVER/Flash4DGS: Flash4DGS: Fast and Compact 4D Gaussian Splatting for Dynamic Scene Rendering (ICLR 2027)

- **ID**: `r-20261221-0004` | **Kind**: `repo` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://github.com/BinCVER/Flash4DGS
- **Code**: https://github.com/BinCVER/Flash4DGS (`released`, license: `3DGS Research License (non-commercial)`)
- **Venue**: ICLR 2027

## One-Liner

ICLR 2027 论文 Flash4DGS 以验证门控 4D 球谐频带激活与 Compact Prefix Storage 实现快速紧凑 4DGS，并配 4D CUDA 前向内核；代码与权重尚未发布。

## Summary

Flash4DGS 针对动态 4DGS 中每个高斯都携带完整角度-时间基函数导致存储与计算开销大的问题，提出仅在联合渲染验证通过后激活 4DSH 候选频带的方案：先在零系数状态下探测下一频带 `[A1,A2,A3,T1,T2]=(3,5,7,16,16)` 的透射率加权敏感性，再用多视角/时间梯度一致性形成有界候选更新，并以两组独立观测的渲染损失下降作为激活门控，最终以 Compact Prefix Storage 保存活跃频带。作者报告配合融合前向 4D CUDA 推理内核，在 Neural 3D Video 上达到 1,841 FPS、32.34 dB PSNR、71 MB、6.4% 活跃非 DC 行；在 MeetRoom 上达到 2,377 FPS、46 MB、3.8% 活跃非 DC 行。仓库目前仅公开论文与项目页，训练代码、光栅化器与预训练权重标注为 Coming Soon，计划采用非商业研究许可。

## Project Applicability

- **3d-pipeline**: 频带敏感性探测、多视角梯度一致性与渲染验证的组合可用于动态 4DGS 训练中的自适应压缩/裁剪；当前仅 README 与论文信息，建议跟踪代码、CUDA 光栅化器与权重发布。
- **4dgs-spatial-platform**: 其按需激活 4DSH 频带、紧凑前缀存储与高帧率 4D 前向内核，为动态 4DGS 资产的体积压缩、按场景复杂度分配表示预算与实时播放提供了直接参考；需等代码与权重发布后再评估向 Web/WebGPU 管线的迁移成本。

## Verification & Evidence

- **Read Depth**: `deep`
- README (`BinCVER/Flash4DGS`): 论文已被 ICLR 2027 接收，训练代码、验证门控 4DSH 分配器、融合 CUDA 4D 光栅化器与预训练权重均标注为 Coming Soon，计划采用非商业研究用途的 Gaussian-Splatting License。
- README: Flash4DGS 仅在零系数探测与多视角梯度一致性通过后激活 4DSH 的 `[A1,A2,A3,T1,T2]=(3,5,7,16,16)` 候选频带，并以 Compact Prefix Storage 存储活跃非 DC 行。
- README 表格（作者报告）: Neural 3D Video 上 1,841 FPS、32.34 dB PSNR、71 MB、6.4% 活跃非 DC 行；MeetRoom 上 2,377 FPS、32.32 dB PSNR、46 MB、3.8% 活跃非 DC 行。
- README: 7k 迭代训练在 Neural 3D Video 上约 6.4 分钟，相比 7k Uniform 4DSH 报告 +0.86 dB；VRU Basketball 上 7k 迭代为 875 FPS、29.18 dB、88 MB。

## Updates

- **2026-12-23 [milestone]**: Flash4DGS 正式开源完整训练/推理代码、CUDA 4D 光栅化器与 16 场景预训练权重（3DGS Research License），并附带零依赖 WebGL2 4DGS 工作室 FlashSplat 与 HF 模型流式加载；单卡 RTX 4090 7k 迭代约 6.4 分钟。 ([link](https://arxiv.org/abs/2612.30011))
