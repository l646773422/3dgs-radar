---
schema_version: 1
id: "r-20261218-0060"
title: "TimeResGS: Temporally Resamplable 4D Gaussian Splatting for Volumetric Video"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.16838"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.16838"
arxiv_version: 2
aliases: ["arxiv:2612.16838"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# TimeResGS: Temporally Resamplable 4D Gaussian Splatting for Volumetric Video

- **ID**: `r-20261218-0060` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.16838
- **Code**: `none`

## One-Liner

面向高帧率/慢动作体积视频播放提出时间可重采样 4DGS（TimeResGS），用多局部规范锚点与 Beta 核时间不透明度消除拖影并支持任意子帧渲染。

## Summary

TimeResGS 放弃全序列单一规范状态或恒定速度假设，在时间轴上布置多个局部规范锚点并由时间条件运动场插值实现帧间非线性运动，同时以 Beta 核不透明度替代高斯时间衰减，使原语在时间区间内保持覆盖而在边界快速淡出，显著减少时间拖影并提升任意子帧重采样与多视角一致性。

## Project Applicability

- **4dgs-spatial-platform**: 头显 72/90Hz 刷新率往往高于源视频帧率（24/30fps），支持连续子帧重采样的 4DGS 表示对消除快动作拖影尤为重要。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：多局部规范锚点 + 非线性时间运动场 + Beta 核时间不透明度，专为任意子帧高帧率与慢动作体积视频设计。
