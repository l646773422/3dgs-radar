---
schema_version: 1
id: "r-20261218-0025"
title: "AutoCOLMAP: An Agentic Harness for Tuning SfM in 3D Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.25372"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.25372"
arxiv_version: 1
aliases: ["arxiv:2612.25372"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# AutoCOLMAP: An Agentic Harness for Tuning SfM in 3D Gaussian Splatting

- **ID**: `r-20261218-0025` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.25372
- **Code**: `none`

## One-Liner

面向手持移动采集的智能体化 COLMAP 自动调参框架 AutoCOLMAP，在 ARKitScenes/ScanNet++/MuSHRoom 上实现超 91% 帧注册率。

## Summary

COLMAP 包含约 100 项特征提取、匹配与增量建图参数，3DGS 管线通常直接沿用默认值而导致手持视频注册率与重建质量下降。AutoCOLMAP 先诊断图像统计与元数据以确定初始配置与搜索空间，再由 LLM Agent 通过短时 3DGS 训练的留出视角得分闭环寻优，在多个手持移动基准及 5 个 3DGS 主干上均取得最佳渲染质量。

## Project Applicability

- **3d-pipeline**: 高度契合消费级手机视频重建痛点，其采集诊断指标与参数搜索空间设计可直接用于自动化预处理调优。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：在 ARKitScenes、ScanNet++、MuSHRoom 手持采集上注册率超 91%，5 个 3DGS 主干质量全面领先默认 COLMAP。
