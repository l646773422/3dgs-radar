---
schema_version: 1
id: "r-20261225-0015"
title: "Representing Long Volumetric Video with Temporal Gaussian Hierarchy"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["4dgs-dynamic", "compression-formats", "rendering-optimization"]
url: "https://arxiv.org/abs/2412.09608"
code_status: "released"
code_url: "https://github.com/dendenxu/fast-gaussian-rasterization"
license: "MIT"
venue: null
arxiv_id: "2412.09608"
arxiv_version: 1
aliases: ["arxiv:2412.09608", "github_repo_id:784043644"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Representing Long Volumetric Video with Temporal Gaussian Hierarchy

- **ID**: `r-20261225-0015` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2412.09608
- **Code**: https://github.com/dendenxu/fast-gaussian-rasterization (`released`, license: `MIT`)

## One-Liner

Temporal Gaussian Hierarchy 用多级 4D 高斯层次按内容变化速度分层并自适应共享图元，紧凑建模分钟级长体积视频，训练/渲染显存近乎恒定，视觉质量保持 SOTA。

## Summary

arXiv:2412.09608（cs.CV/cs.GR/cs.MM；本次为 replace 公告，非新作）针对从多视角 RGB 视频重建长时体积视频：现有 4D 表示（特征网格、点云序列）通常限于 1–2 s 短片且长视频显存开销大。作者观察到动态场景不同区域变化速度不同，提出 Temporal Gaussian Hierarchy：构建多级 4D 高斯图元层次，每级分别描述不同变化程度的区域，并自适应共享高斯图元表示跨时间片段未变内容，从而减少图元数量；树状结构使任一时刻只需图元子集表示，训练/渲染的 GPU 显存与视频长度近乎无关。实验在训练成本、渲染速度与存储上优于对比方法，作者称是首个能高效处理分钟级体积视频且保持 SOTA 渲染质量的方法。项目页 zju3dv.github.io/longvolcap，未见代码链接。

## Project Applicability

- **3d-pipeline**: 若后续扩展到长时多视角动态重建，可参考按变化程度分层共享图元的压缩思路；注意这是 2024 年论文的 replace 公告，非新进展。
- **4dgs-spatial-platform**: 长时 4DGS 的层次化共享与按时刻取子集思想对动态内容流式/LOD 与显存预算有参考；论文偏离线重建表示，需看是否开源及能否转换为 Web 可用动态格式。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2412.09608`): 提出多级 4D 高斯层次表示，按区域变化速度分层并自适应共享图元，使任一时刻只需图元子集表示，训练/渲染 GPU 显存与视频长度近乎无关。
- arXiv 摘要: 可处理分钟级体积视频并保持 SOTA 渲染质量，在训练成本、渲染速度与存储上优于对比方法；项目页 zju3dv.github.io/longvolcap；本次为 replace 公告。

## Updates

- **2026-12-30 [code_released]**: code_released：dendenxu/fast-gaussian-rasterization（MIT，1221 stars，11 个代码文件）登记为论文 2412.09608 实质代码；README 称几何着色器+GPU 全局排序渲染快 5–10×（离线 2–3×），高像素点比更显著；不支持 backward、alpha 通道有已知缺陷，需 NVIDIA CUDA-OpenGL 互操作（不支持 WSL/macOS）；pip install fast_gauss 可作为 diff_gaussian_rasterization 替代。 ([link](https://github.com/dendenxu/fast-gaussian-rasterization))
