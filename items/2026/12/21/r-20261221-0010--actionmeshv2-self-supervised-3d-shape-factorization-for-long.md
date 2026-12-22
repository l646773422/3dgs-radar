---
schema_version: 1
id: "r-20261221-0010"
title: "ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "reconstruction"]
url: "https://arxiv.org/abs/2612.29558"
code_status: "released"
code_url: "https://github.com/facebookresearch/actionmeshv2"
license: "NOASSERTION"
venue: null
arxiv_id: "2612.29558"
arxiv_version: 1
aliases: ["arxiv:2612.29558", "github_repo_id:1497621096", "url:https://huggingface.co/papers/2612.29558", "url:https://github.com/facebookresearch/actionmeshv2"]
related_ids: []
sources: ["arxiv_rss@2026-12-21", "github_radar@2026-12-22"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ActionMeshV2: Self-Supervised 3D Shape Factorization for Long 4D Generation

- **ID**: `r-20261221-0010` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.29558
- **Code**: https://github.com/facebookresearch/actionmeshv2 (`released`, license: `NOASSERTION`)

## One-Liner

ActionMeshV2 将预训练 3D 生成器的 VecSet 潜变量分解为固定身份与每帧 128 个表面变形节点，统一驱动网格与 3DGS 的 4D 动作生成；端到端较 ActionMesh 快 11×，长序列最高提升 23%。

## Summary

ActionMeshV2 面向视频驱动的 3D 资产生成式动画：不逐帧重新生成资产 3D 潜变量，而是把预训练 3D 生成器的通用 VecSet 潜变量分解为固定身份（描述形状）与紧凑姿态（由表面稀疏显式变形节点给出）。学习到的 decoupler 提取身份，coupler 将身份与任意新姿态节点组合恢复动画资产潜变量；动画由此归结为以视频和一次性提取身份为条件、仅对每帧 128 个节点做扩散的紧凑运动空间，且表示无关，同一个运动扩散模型可驱动网格与 3D 高斯。由于身份从不重新生成，长序列不会漂移。作者在 ActionBench 上报告两种表示均优于先前工作，端到端较 ActionMesh 快 11×，长序列指标最高提升 23%。属生成式 4D 动画而非重建/渲染管线改进。

## Project Applicability

- **4dgs-spatial-platform**: 可作为动态 4DGS 资产生成的轻量运动表示参考（身份与运动解耦、128 节点/帧）；当前不涉及重建、压缩或 Web 播放，列为生成侧观察。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要: 每帧 128 个表面变形节点替代数千潜变量 token，单一运动扩散模型同时驱动网格与 3D 高斯，ActionBench 上端到端快 11×、长序列最高 +23%。

## Updates

- **2026-12-22 [code_released]**: facebookresearch/actionmeshv2 开源推理代码（169 stars, 25 forks）：支持 Video→4D 与 {Video+3D}→4D，可输出网格或逐帧 3DGS PLY，权重托管于 Hugging Face；README 要求 NVIDIA GPU、PyTorch ≥2.4 及 gsplat、TripoSG/TripoSplat 等依赖；仓库许可元数据为 NOASSERTION。 ([link](https://github.com/facebookresearch/actionmeshv2))
