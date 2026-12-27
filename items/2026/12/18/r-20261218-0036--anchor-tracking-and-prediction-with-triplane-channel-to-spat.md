---
schema_version: 1
id: "r-20261218-0036"
title: "Anchor Tracking and Prediction with Triplane Channel-to-Spatial Mapping for Dynamic Gaussian Splatting Compression"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "compression-formats"]
url: "https://arxiv.org/abs/2612.23390"
code_status: "none"
code_url: "https://github.com/Vincentqyw/cv-arxiv-daily"
license: null
venue: "2026 IEEE 9th International Conference on Multimedia Information Processing and Retrieval (MIPR), 2026"
arxiv_id: "2612.23390"
arxiv_version: 1
aliases: ["arxiv:2612.23390", "doi:10.1109/mipr70517.2026.00051"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-27T05:39:52Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Anchor Tracking and Prediction with Triplane Channel-to-Spatial Mapping for Dynamic Gaussian Splatting Compression

- **ID**: `r-20261218-0036` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.23390
- **Code**: https://github.com/Vincentqyw/cv-arxiv-daily (`none`, license: `unknown`)
- **Venue**: 2026 IEEE 9th International Conference on Multimedia Information Processing and Retrieval (MIPR), 2026

## One-Liner

IEEE MIPR 2026 论文，在 TVGS 基础上加入动态锚点跟踪预测与 YUV 像素重排（Pixel-Shuffle），显著降低动态 3DGS 码率。

## Summary

论文针对三平面动态 3DGS 难以建模大运动的问题，提出按时序运动更新稀疏锚点位置的锚点移动机制、利用时序冗余的位置预测编码，以及面向 YUV 视频格式的通道到空间像素重排打包策略，在多组动态 3D 序列上取得显著 BD-rate 节省。

## Project Applicability

- **4dgs-spatial-platform**: YUV 打包与锚点时序预测对 Web 端 4DGS 视频流传输码率控制具有参考价值。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：锚点移动+时序位置预测+YUV pixel-shuffle 打包，相对原始 TVGS 获得显著 BD-rate 节省。

## Updates

- **2026-12-27 [venue_accepted]**: arXiv journal_ref 确认 MIPR 2026 收录；方法与实验无变化，维持 watchlist 3.4。 ([link](https://arxiv.org/abs/2612.23390))
