---
schema_version: 1
id: "r-20261221-0009"
title: "InstantGS: Redesigning 3D Gaussian Splatting for Subsecond Training"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.7
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["reconstruction", "rendering-optimization", "pruning-distillation", "4dgs-dynamic"]
url: "https://arxiv.org/abs/2612.29510"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.29510"
arxiv_version: 1
aliases: ["arxiv:2612.29510"]
related_ids: ["r-20261218-0047", "r-20261218-0048", "r-20261218-0049"]
sources: ["arxiv_rss@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-21T05:39:06Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# InstantGS: Redesigning 3D Gaussian Splatting for Subsecond Training

- **ID**: `r-20261221-0009` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.29510
- **Code**: `none`

## One-Liner

InstantGS 以证据引导密度控制与 GPU 训练流水线重设计，将 3DGS 单场景训练压至 0.31–0.60 秒（RTX 5090，较 3DGS 快 960–2900×、较 LiteGS 49–66×），并支持实时流式 4D 重建。

## Summary

InstantGS 针对 3DGS 逐场景训练仍是交互式重建瓶颈的问题，在不依赖预训练重建模型的前提下协同重设计优化算法与 GPU 执行。算法上提出证据引导密度控制：在固定 3×3×3 探针格上预累积统计，仅对满足父高斯分裂条件且颜色梯度幅值显著的探针创建子高斯；并用 Adam 优化器已维护的透明度梯度二阶矩近似移除损失 ΔL_i≈v_i/[2(1-o_i)^2]，据此剪枝。系统侧基于 SAD-GS 融合 Long-Axis Split、LiteGS Morton 排序/重排瓦片/重排调度/16×8 瓦片半精度混合、Taming-3DGS 可见高斯更新、AdamW-GS 尺度正则、渐进分辨率训练与二元熵透明度正则，并以多视图批处理减少同步、访存流量与重复计算。作者报告在单张 RTX 5090 上三大标准基准平均训练 0.31–0.60 秒，较原版 3DGS 加速 960–2900×、较 LiteGS 加速 49–66×且渲染质量相当；Mip-NeRF 360 平均 0.60 秒（>1300× 与 49×）。该加速还可集成到静态在线重建与动态场景实时流式 4D 重建。未在论文/项目页发现开源代码链接。

## Project Applicability

- **3d-pipeline**: 可直接借鉴其探针统计密度控制、优化器二阶矩剪枝与多视图批处理 GPU 执行改造，用于降低移动端采集场景的 3DGS 重建等待时间；需关注代码与 CUDA 实现后续是否开源。
- **4dgs-spatial-platform**: 其将优化集成到动态场景在线重建后实现实时流式 4D 重建，可为 4DGS 内容的快速采集与实时更新提供上游提速参考；不直接改变 Web 端渲染。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML (`2612.29510v1`): 证据引导密度控制在固定 3×3×3 探针格累积统计，仅当探针满足分裂条件且颜色梯度幅值显著时创建子高斯，无需额外渲染。
- arXiv HTML: 以优化器已维护的透明度梯度二阶矩近似移除损失 ΔL_i≈v_i/[2(1-o_i)^2] 做优化器引导剪枝；并用多视图批处理降低同步与访存开销。
- arXiv HTML: 基座融合 SAD-GS、Long-Axis Split、LiteGS Morton 排序与 16×8 瓦片半精度混合、Taming-3DGS 可见高斯更新、AdamW-GS 尺度正则、渐进分辨率及二元熵透明度正则。
- arXiv HTML: 单张 RTX 5090 上三大基准平均训练 0.31–0.60 秒，较 3DGS 快 960–2900×、较 LiteGS 快 49–66×；Mip-NeRF 360 平均 0.60 秒（>1300× / 49×），并支持静态在线与实时流式 4D 重建。
