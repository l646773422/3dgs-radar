---
schema_version: 1
id: "r-20261225-0025"
title: "WorldVerse: Any Views To Compose, One World To Traverse"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["reconstruction", "4dgs-dynamic"]
url: "https://arxiv.org/abs/2612.39578"
code_status: "released"
code_url: "https://github.com/YuxueYang1204/WorldVerse"
license: "Apache-2.0"
venue: null
arxiv_id: "2612.39578"
arxiv_version: null
aliases: ["arxiv:2612.39578", "url:https://huggingface.co/papers/2612.39578", "github_repo_id:1508809033"]
related_ids: []
sources: ["huggingface_daily@2026-12-25", "huggingface_daily@2026-12-26", "huggingface_daily@2026-12-27", "huggingface_daily@2026-12-28"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# WorldVerse: Any Views To Compose, One World To Traverse

- **ID**: `r-20261225-0025` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.39578
- **Code**: https://github.com/YuxueYang1204/WorldVerse (`released`, license: `Apache-2.0`)

## One-Liner

WorldVerse 用帧级 VAE latent + 双向联合注意力解耦视角与序列，以基于位姿序的 RankRoPE 保证轨迹平滑/置换不变/空间记忆，并以统一 3D 渲染引导注入点云或 3DGS 先验，支持单图探索、稀疏视角 NVS 与 3DGS 增强。

## Summary

arXiv:2612.39578（cs.CV；huggingface_daily 发现）提出通用视频扩散世界模型 WorldVerse，统一精确相机控制、灵活视角组织与跨视角一致合成。三项设计：(1) 帧级 VAE latent 与双向联合注意力将视角与顺序 clip 解耦，一次前向支持离散、连续与混合布局；(2) Rank-Based Rotary Positional Encoding（RankRoPE）用位姿秩替代帧索引，带来轨迹平滑、置换不变与跨重访空间记忆；(3) 统一 3D 渲染引导在 Plücker 射线与仅相机训练之外注入点云或 3DGS 先验，在未观测/损坏区域保持生成先验。作者进一步改造为 4 步自回归变体以支持流式长时程探索。实验显示其在单图探索（精确相机控制与空间记忆）、稀疏视角 NVS 与 3DGS 增强上表现突出。项目页 world-verse.github.io，未见代码链接。

## Project Applicability

- **4dgs-spatial-platform**: 偏生成式世界模型，但 3DGS 先验引导与稀疏视角 NVS 对平台浏览时的空洞补全/增强有潜在参考；需评估生成延迟与一致性，非直接渲染技术。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.39578`): WorldVerse 以帧级 VAE latent 与双向联合注意力解耦视角/序列，RankRoPE 用位姿秩替代帧索引，统一 3D 渲染引导注入点云或 3DGS 先验；并提供 4 步自回归变体。
- arXiv 摘要: 在单图探索、稀疏视角 NVS 与 3DGS 增强上表现突出；项目页 world-verse.github.io，未见代码链接。

## Updates

- **2026-12-30 [code_released]**: code_released：YuxueYang1204/WorldVerse 作为 2612.39578 实质代码登记（43 代码文件，Apache-2.0，47 stars）；原条目维持 watchlist 2.8。 ([link](https://github.com/YuxueYang1204/WorldVerse))
