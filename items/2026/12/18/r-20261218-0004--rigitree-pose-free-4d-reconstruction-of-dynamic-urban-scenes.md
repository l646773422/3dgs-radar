---
schema_version: 1
id: "r-20261218-0004"
title: "RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "4dgs-dynamic", "calibration"]
url: "https://arxiv.org/abs/2612.27727"
code_status: "released"
code_url: "https://github.com/Irautak/Panoramic_rec4D"
license: null
venue: null
arxiv_id: "2612.27727"
arxiv_version: 1
aliases: ["arxiv:2612.27727"]
related_ids: []
sources: ["arxiv_rss@2026-12-18", "arxiv_rss@2026-12-19"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-19T02:07:21Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# RigiTree: Pose-Free 4D Reconstruction of Dynamic Urban Scenes from a Moving Camera Rig

- **ID**: `r-20261218-0004` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.27727
- **Code**: https://github.com/Irautak/Panoramic_rec4D (`released`, license: `unknown`)

## One-Liner

利用多相机刚性阵列共享轨迹约束实现无外参位姿、无 LiDAR 与 3D 框标注的动态城市场景 4DGS 重建（已开源代码）。

## Summary

RigiTree 针对标定好的移动多相机或 360° 相机阵列，结合阵列感知 SfM、跨相机运动目标轨迹关联以及自车运动补偿的场景流检测，将动态场景重建为显式 4D 高斯。相比单相机估计将位姿误差降低一个数量级，在 ReplayDrive 与 Argoverse 2 上超越依赖真值位姿与 3D 边界框的方法。

## Project Applicability

- **3d-pipeline**: 虽然实验偏向城市场景，但其相机阵列共享刚体轨迹约束与动态目标剔除思路可迁移至多目/全景移动采集重建。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：利用移动相机阵列共享刚体轨迹约束 SfM 位姿与 4D 高斯重建，并开源代码。
