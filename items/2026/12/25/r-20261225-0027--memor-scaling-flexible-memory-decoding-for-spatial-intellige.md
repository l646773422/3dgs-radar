---
schema_version: 1
id: "r-20261225-0027"
title: "Memor: Scaling Flexible Memory Decoding for Spatial Intelligence"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.6
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction", "calibration", "benchmarks-datasets", "4dgs-dynamic"]
url: "https://arxiv.org/abs/2612.38632"
code_status: "released"
code_url: "https://github.com/facebookresearch/memor"
license: "NOASSERTION (alpha; README plans MIT in Q1 2027)"
venue: null
arxiv_id: "2612.38632"
arxiv_version: null
aliases: ["arxiv:2612.38632", "url:https://huggingface.co/papers/2612.38632"]
related_ids: []
sources: ["huggingface_daily@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Memor: Scaling Flexible Memory Decoding for Spatial Intelligence

- **ID**: `r-20261225-0027` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.38632
- **Code**: https://github.com/facebookresearch/memor (`released`, license: `NOASSERTION (alpha; README plans MIT in Q1 2027)`)

## One-Liner

Memor 是 6B 姿态几何预训练「场景记忆」基础模型：同一 SceneMemory 供 3D 重建、4D 跟踪、3D 语言定位、导航与静动态 NVS 解码；无需 BA 在最多 2,048 视角上匹配或超过 SfM。

## Summary

arXiv:2612.38632（cs.CV；Meta 与 CMU）提出 Memor：认为空间智能各项任务共享同一计算——把图像编码为潜在场景记忆再读出——并验证仅用姿态与几何预训练即可得到一个服务多种任务的记忆。Memor 的 backbone 由图像编码器与记忆 transformer 组成，每个 block 先做视图内帧级注意力再做跨视图全局注意力；离线时双向处理所有视图，在线时以 rolling causal 方式按 chunk 到达、每块全局注意力仅通过前序 chunk 的最终记忆读取（记忆随场景增长），同一套权重同时支持离线与在线。所有任务通过统一接口读取记忆：4 层 cross-attention 解码器接收任意查询（图像 patch、3D 点、相机射线、短语、可学习嵌入或生成用噪声 token），独立或作为集合读出，再由轻量任务头输出。预训练用 2.4T tokens、8M 场景、最多 1,024 视角，训练上下文达 1M tokens；6B 模型在离线与在线均为最准确前馈重建模型，无需 bundle adjustment 在最多 2,048 视角上匹配或超过 SfM；冻结 backbone 仅训练任务解码器（≤5% 预训练 GPU 时），在 4D 跟踪、3D 语言定位、机器人导航、静态与动态新视角合成上媲美或超过专用方法，且四项任务随预训练规模提升。作者称将发布模型、基准与训练配方。GitHub 已有 alpha 仓库 facebookresearch/memor（90 stars；HuggingFace 权重 facebook/memor；提供 Memor 与 Geometry/Tracking/Grounding/Navigation 解码器 API，支持 build_memory 双向与 memory.extend 流式任意 chunk、视角置换不变；README 路线图称 2027 Q1 转 MIT，当前 license 为 NOASSERTION）。

## Project Applicability

- **3d-pipeline**: 直接对标 VGGT/DA3 与 SfM/BA 前馈重建链路：同权重离线双向与在线流式、无需 BA 在最多 2,048 视角可与 SfM 持平，且冻结 backbone 的任务解码器可低成本派生 4D 跟踪/深度等；当前仅 alpha 权重与推理代码，许可 NOASSERTION（计划 2027 Q1 MIT），需实测显存/吞吐与手机拍摄场景精度。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 全文 (`2612.38632`): 6B 模型仅用姿态与几何预训练（2.4T tokens、8M 场景、最多 1,024 视角），构建同一 SceneMemory，由 4 层 cross-attention 解码器读出 3D 重建/4D 跟踪/3D 语言定位/导航/静动态 NVS。
- 全文摘要/引言: 6B 模型在离线与在线均最准确，无需 BA 在最多 2,048 视角上匹配或超过 SfM；冻结 backbone 仅训任务解码器（≤5% 预训练 GPU 时），四项任务随预训练规模提升，训练上下文达 1M tokens。
- GitHub README (`facebookresearch/memor`): 提供 HuggingFace 权重 `facebook/memor` 与 Memor/GeometryDecoder/TrackingDecoder/GroundingDecoder/NavigationDecoder；支持 `build_memory` 双向与 `memory.extend` 流式（任意 chunk、视角置换不变），alpha 版计划 2027 Q1 转 MIT。
- GitHub 元数据: 90 stars / 9 forks / Python / NOASSERTION，更新 2026-12-24；README 路线图列出 looping、效率-Pareto 模型族（含边缘部署小模型）、训练脚本与 TDX/Long-Context/SLAM 基准。
