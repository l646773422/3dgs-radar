---
schema_version: 1
id: "r-20261225-0003"
title: "Inner PieceS: Temporally Consistent Depth for Dynamic Regions via Piecewise-Rigid Motion Averaging"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction", "4dgs-dynamic"]
url: "https://arxiv.org/abs/2612.40637"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.40637"
arxiv_version: 1
aliases: ["arxiv:2612.40637"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Inner PieceS: Temporally Consistent Depth for Dynamic Regions via Piecewise-Rigid Motion Averaging

- **ID**: `r-20261225-0003` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.40637
- **Code**: `none`

## One-Liner

Inner PieceS 是 training-free、模型无关方法：把运动内容分解为近似刚性小块，用多帧对 2D tracks 运动平均聚合邻帧深度，VGGT-Ω/MegaSaM/DA3 动态区域一致性误差降 21–35%。

## Summary

arXiv:2612.40637v1（cs.CV，2026-12-25）关注 4D 重建与机器人所需的时序一致深度，尤其是运动物体：前馈模型深度逐帧抖动，优化类方法主要稳定静态背景。作者提出 Inner PieceS（IPS），无需训练且模型无关：将运动内容分解为近似刚性小块，对每块结合预测深度与 2D tracks 估计多帧对间刚体运动，以运动平均使其一致，再用这些运动稳健聚合相邻帧对每点预测的深度。为衡量时序一致性，作者沿点轨迹比较预测与 GT 的 3D 位移并按深度归一化。应用到 VGGT-Ω、MegaSaM、Depth Anything 3，在 MPI Sintel 与 Dynamic Replica 上将动态区域一致性误差降低 21–35%，并在所有设置改善 AbsRel，真实视频定性收益明显。未见代码链接。

## Project Applicability

- **3d-pipeline**: 可评估作为 VGGT-Ω/DA3 等前馈深度或动态场景初始化的 training-free 时序一致性后处理；需引入 2D tracks（如 CoTracker 等），仅摘要，未见耗时与代码。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.40637`): 提出 training-free、model-agnostic 的 Inner PieceS：将运动内容分解为近似刚性小块，结合预测深度与 2D tracks 估计多帧对刚体运动、运动平均并聚合邻帧深度。
- arXiv 摘要: 在 VGGT-Ω、MegaSaM、Depth Anything 3 上，MPI Sintel 与 Dynamic Replica 动态区域时序一致性误差降 21–35%，所有设置 AbsRel 改善。
