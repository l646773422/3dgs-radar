---
schema_version: 1
id: "r-20261218-0042"
title: "PoseSpecGS: Pose-Aligned Multimodal Gaussian Splatting with Spectrum-Response Rendering"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["3d-pipeline"]
tags: ["calibration", "reconstruction"]
url: "https://arxiv.org/abs/2612.22300"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.22300"
arxiv_version: 1
aliases: ["arxiv:2612.22300"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# PoseSpecGS: Pose-Aligned Multimodal Gaussian Splatting with Spectrum-Response Rendering

- **ID**: `r-20261218-0042` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.22300
- **Code**: `none`

## One-Liner

提出光谱响应渲染与跨模态位姿对齐框架 PoseSpecGS，无需已知外参或帧同步即可将多传感器图像联合重建为统一 3DGS。

## Summary

PoseSpecGS 在共享高斯光谱特征上施加紧凑模态通道响应算子，并通过 RGB 引导重投影一致性将辅助模态相机注册并联合优化至 RGB SfM 骨架，同时支持静态与时间条件多模态重建。

## Project Applicability

- **3d-pipeline**: 若后续接入多相机/异构传感器（如热成像、多光谱）协同采集，其无外参跨模态对齐思路具备参考价值。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：无需已知阵列外参或同步帧，利用 RGB 引导重投影一致性完成跨模态相机位姿与共享高斯联合优化。
