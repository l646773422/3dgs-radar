---
schema_version: 1
id: "r-20261225-0019"
title: "Depth Anything 3: Recovering the Visual Space from Any Views"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction", "calibration", "benchmarks-datasets"]
url: "https://arxiv.org/abs/2511.10647"
code_status: "released"
code_url: "https://github.com/ByteDance-Seed/Depth-Anything-3"
license: "Apache-2.0"
venue: null
arxiv_id: "2511.10647"
arxiv_version: 2
aliases: ["arxiv:2511.10647", "github_repo_id:1094841344"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Depth Anything 3: Recovering the Visual Space from Any Views

- **ID**: `r-20261225-0019` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2511.10647
- **Code**: https://github.com/ByteDance-Seed/Depth-Anything-3 (`released`, license: `Apache-2.0`)

## One-Liner

Depth Anything 3（DA3）用单一普通 Transformer 主干加 singular depth-ray 预测目标，从任意数量视图、有无相机位姿均可预测空间一致几何；相对 VGGT 相机位姿精度平均提升 44.3%、几何精度提升 25.1%。

## Summary

arXiv:2511.10647（cs.CV；本次 replace 公告）提出 Depth Anything 3（DA3）：从任意数量视觉输入（有无已知相机位姿均可）预测空间一致几何。作者给出两点极简建模洞察：单一普通 transformer（如 vanilla DINO encoder）足以作主干而无需架构特化；单一 depth-ray 预测目标即可免去复杂多任务学习。通过 teacher-student 训练范式，模型细节与泛化达到 Depth Anything 2 水平。作者建立覆盖相机位姿估计、任意视图几何与视觉渲染的新视觉几何基准，DA3 在全部任务达到新 SOTA，相对此前 SOTA VGGT 相机位姿精度平均提升 44.3%、几何精度提升 25.1%，并超过 DA2 的单目深度；所有模型仅在公开学术数据集训练。该模型已被近期前馈 4DGS 工作（如 2612.40687）用作几何/相机 backbone。

## Project Applicability

- **3d-pipeline**: 作为 VGGT 的直接继任者与多篇前馈重建/4DGS 工作的几何 backbone，应纳入 pose-free 重建与相机估计的基线/候选组件评估；这是 2025-11 论文的 replace 公告，需核验版本差异。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2511.10647`): DA3 用单一普通 transformer 主干（如 vanilla DINO encoder）与 singular depth-ray 预测目标，从任意数量视图、有无位姿均可预测空间一致几何；teacher-student 训练，仅在公开学术数据集训练。
- arXiv 摘要: 新视觉几何基准全部任务 SOTA，相对 VGGT 相机位姿精度平均 +44.3%、几何精度 +25.1%，并超过 DA2 单目深度；本次为 replace 公告。

## Updates

- **2026-12-30 [code_released]**: code_released：ByteDance-Seed/Depth-Anything-3 作为 2511.10647 官方代码登记（Apache-2.0，100 代码文件，6903 stars/765 forks）；README 显示 DA3 各系列模型、Gradio Web UI、CLI、glb/npz/ply/3DGS 导出与 DA3-Streaming（<12 GB 显存长视频滑窗）均已发布；原条目由 3.9 观察上调至 4.0。 ([link](https://github.com/ByteDance-Seed/Depth-Anything-3))
- **2026-12-30 [arxiv_revision]**: arXiv v2 检测：2511.10647 出现 v2；未逐项深读修订内容，维持 watchlist 3.9。 ([link](https://arxiv.org/abs/2511.10647v2))
