---
schema_version: 1
id: "r-20261230-0005"
title: "Separating Look-Alike Places and Aligning Revisits in Feed-Forward 3D Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction", "benchmarks-datasets"]
url: "https://arxiv.org/abs/2612.46116"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.46116"
arxiv_version: 1
aliases: ["arxiv:2612.46116"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Separating Look-Alike Places and Aligning Revisits in Feed-Forward 3D Reconstruction

- **ID**: `r-20261230-0005` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.46116
- **Code**: `none`

## One-Liner

Odo3R 将视觉里程计位姿注入冻结前馈重建模型（π³），在外观相似房间重复布局中区分不同空间并对齐重访，HotelTwins-Real 上联合成功 AUC 由 0.03 提至 0.79，并可迁移到 Pi3X、VGGT、MapAnything。

## Summary

摘要针对前馈重建仅靠外观关联、在重复布局环境（如相似酒店房间）会合并不同地点且重访漂移的问题：用冻结前馈模型 π³ 在连续帧重叠窗口估计视觉里程计并串联局部轨迹，将尺度归一化相对里程计位姿经可训练 pose-injection blocks 注入稀疏关键帧全局注意力；训练序列同时覆盖外观相似但里程计可分开的房间与里程计无法对齐的重访。HotelTwins-Real 上将基模型 π³ 联合成功 AUC 从 0.03 提到 0.79，并通用地提升 Pi3X、VGGT、MapAnything；同时提出 HotelTwins 渲染与真实基准（将发布）。仅摘要口径，未见代码链接。

## Project Applicability

- **3d-pipeline**: 对长视频/多会话前馈重建中重复场景区分与重访对齐有参考价值，等待 HotelTwins 基准发布。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：冻结 π³ 估计重叠窗口视觉里程计，pose-injection blocks 注入全局注意力
- 候选摘要：HotelTwins-Real 联合成功 AUC 0.03→0.79，并提升 Pi3X、VGGT、MapAnything
