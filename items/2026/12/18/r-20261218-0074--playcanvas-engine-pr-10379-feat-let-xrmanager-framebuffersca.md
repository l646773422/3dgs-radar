---
schema_version: 1
id: "r-20261218-0074"
title: "playcanvas/engine PR #10379: feat: Let XrManager#framebufferScaleFactor change during an XR session"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10379"
code_status: "released"
code_url: "https://github.com/playcanvas/engine/pull/10379"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10379", "url:https://github.com/playcanvas/engine/pull/10379"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/engine PR #10379: feat: Let XrManager#framebufferScaleFactor change during an XR session

- **ID**: `r-20261218-0074` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10379
- **Code**: https://github.com/playcanvas/engine/pull/10379 (`released`, license: `MIT`)

## One-Liner

playcanvas/engine PR #10379 支持在活跃 WebXR 会话中动态修改 `framebufferScaleFactor`（重建 XR 图层并保留注视点设置），Quest 3 实测 0.7 缩放可由 76fps 拉回满 90fps。

## Summary

此前 WebXR 帧缓冲缩放比例仅能在会话启动时指定。该 PR 在 WebGL（`updateRenderState({ baseLayer })`）与 WebGPU（`updateRenderState({ layers })`）下实现无缝会话内图层重建与旧图层安全销毁，使应用可在场景负载飙升时动态降分辨率保帧率而无需重启 XR 会话。

## Project Applicability

- **4dgs-spatial-platform**: 动态分辨率缩放（DRS）是保障 3DGS/4DGS 头显 72/90Hz 稳帧的核心防线，该 WebGL/WebGPU 切层实现可直接作为工程范本。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10379 描述：Quest 3 WebGL 测试场景全分辨率 76fps，动态降至 scale=0.7 后稳跑 90fps，且保留 fixedFoveation。
