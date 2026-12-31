---
schema_version: 1
id: "r-20261230-0008"
title: "OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.6
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.46525"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.46525"
arxiv_version: 1
aliases: ["arxiv:2612.46525"]
related_ids: []
sources: ["arxiv_rss@2026-12-30", "arxiv_rss@2026-12-31"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# OmniNWM-fast: Real-Time Interactive 4D World Modeling for Autonomous Driving

- **ID**: `r-20261230-0008` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.46525
- **Code**: `none`

## One-Liner

OmniNWM-fast 将 50 步双向驾驶世界模型蒸馏为少步因果生成，并在解码帧上无逐场景优化更新四层 4D 高斯场景；单卡 29 Hz 细化渲染、八卡 19.2 FPS（4 步），支持离轨 4D 导航，但属自动驾驶专用。

## Summary

摘要面向自动驾驶 4D 世界模型：基于 OmniNWM 联合多模态潜空间与 canonical Plücker 光线图，把 50 步双向生成器蒸馏为带滚动 KV 缓存的少步因果模型，分阶段蒸馏限制长时漂移；提出几何保护的 Fréchet 距离校准（冻结 ConvNeXt 特征+非对称梯度投影）保持度量深度与语义对齐。每帧解码后更新四层 4D 高斯场景而无需逐场景优化，解耦场景时间与视角使连续离轨导航与冻结时间查看成为可能，单次前向 refiner 实时补全去遮挡，联合传感器头预测 3D 语义占用与 LiDAR。nuScenes 上 8×H100 4 步 19.2 FPS、2 步 31.5 FPS，长时 FVD 降 70.3%；单卡细化视图 29 Hz、联合传感器 90.6 Hz。领域专用性强，仅摘要口径。

## Project Applicability

- **4dgs-spatial-platform**: 4D 高斯场景实时更新与去遮挡 refiner 思路可参考，但自动驾驶场景与多传感器输出不在平台重点内。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：解码帧更新四层 4D 高斯场景，无逐场景优化；解耦场景时间与视角支持离开轨迹导航
- 候选摘要：8×H100 4 步 19.2 FPS；单卡细化视图 29 Hz；nuScenes 长时 FVD 降 70.3%
