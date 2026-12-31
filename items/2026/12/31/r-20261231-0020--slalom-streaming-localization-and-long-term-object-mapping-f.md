---
schema_version: 1
id: "r-20261231-0020"
title: "SLALOM: Streaming Localization And Long-term Object Mapping from Video"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.42257"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.42257"
arxiv_version: null
aliases: ["arxiv:2612.42257", "url:https://huggingface.co/papers/2612.42257"]
related_ids: []
sources: ["huggingface_daily@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SLALOM: Streaming Localization And Long-term Object Mapping from Video

- **ID**: `r-20261231-0020` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.42257
- **Code**: `none`

## One-Liner

SLALOM 是纯 RGB 流式定位与长期物体建图系统：联合训练的多视角 Transformer 从短窗口预测位姿、amodal 3D 框与语义嵌入，持久物体图与长程约束增量因子图联合优化，CA-1M 物体建图 AP15 20.7 超过用 GT 位姿的 MapDet3D，ScanNetV2 ATE 10.2 cm。

## Summary

摘要提出 SLALOM：针对前馈 3D 重建模型缺少个体物体持久表示的问题，构建仅 RGB 的流式相机定位与持久度量尺度物体建图系统。核心为联合训练的多视角 Transformer，从短视频窗口预测相机位姿、amodal 3D 包围框与语义嵌入；局部检测融入持久物体图，重复观测同一物体将长程约束引入增量相机-物体因子图，联合优化同时精化相机轨迹与物体几何。CA-1M 全场景物体建图 AP15 20.7、AP25 14.2（MapDet3D 16.5/10.6 且用 GT 位姿）；ScanNetV2 上 Sim(3) 对齐 ATE 10.2 cm、保尺度 SE(3) 16.9 cm；消融显示联合精化与长程物体关联同时提升两者。项目页 fischer-tom.github.io/projects/slalom。

## Project Applicability

- **3d-pipeline**: 流式视频无位姿定位 + 物体级持久建图参考；其窗口 Transformer + 因子图联合优化可用于长时手机视频重建的一致性评估，非高斯路线，暂无代码。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：多视角 Transformer 从短窗口预测位姿、amodal 3D 框与语义嵌入，融入持久物体图与增量相机-物体因子图联合优化
- 候选摘要：CA-1M AP15 20.7/AP25 14.2 超 GT 位姿 MapDet3D；ScanNetV2 Sim(3) ATE 10.2 cm；项目页 fischer-tom.github.io/projects/slalom
