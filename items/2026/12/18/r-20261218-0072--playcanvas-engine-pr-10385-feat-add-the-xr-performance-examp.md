---
schema_version: 1
id: "r-20261218-0072"
title: "playcanvas/engine PR #10385: feat: Add the xr-performance example: push a headset past its frame budget, then bring it back"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10385"
code_status: "released"
code_url: "https://github.com/playcanvas/engine/pull/10385"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10385", "url:https://github.com/playcanvas/engine/pull/10385"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/engine PR #10385: feat: Add the xr-performance example: push a headset past its frame budget, then bring it back

- **ID**: `r-20261218-0072` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10385
- **Code**: https://github.com/playcanvas/engine/pull/10385 (`released`, license: `MIT`)

## One-Liner

playcanvas/engine PR #10385 新增 `xr-performance` 头显帧预算压测示例，实时展示 180 帧柱状图并在线调节注视点渲染、分辨率与 72–120Hz 刷新率。

## Summary

该示例在 VR 内提供可视化帧耗时柱状图（对照 1000/刷新率 预算线）、CPU/GPU 耗时与掉帧计数，并支持会话内动态切换注视点渲染（0–1）、分辨率缩放（50%–150%）及 72/80/90/120Hz 刷新率。

## Project Applicability

- **4dgs-spatial-platform**: 可参考其 VR 内嵌性能 HUD 与动态分辨率/注视点压测交互，用于评估 3DGS/4DGS 头显稳帧表现。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10385 描述：集成 180 帧预算图、会话内分辨率/注视点/72-120Hz 切换，并明确 WebGL MSAA 下注视点不生效行为。
