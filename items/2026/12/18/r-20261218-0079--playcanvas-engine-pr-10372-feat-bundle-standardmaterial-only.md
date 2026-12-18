---
schema_version: 1
id: "r-20261218-0079"
title: "playcanvas/engine PR #10372: feat!: Bundle StandardMaterial only when used, and make the default material opt-in"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10372"
code_status: "released"
code_url: "https://github.com/playcanvas/engine/pull/10372"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10372", "url:https://github.com/playcanvas/engine/pull/10372"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/engine PR #10372: feat!: Bundle StandardMaterial only when used, and make the default material opt-in

- **ID**: `r-20261218-0079` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10372
- **Code**: https://github.com/playcanvas/engine/pull/10372 (`released`, license: `MIT`)

## One-Liner

playcanvas/engine PR #10372 将 `StandardMaterial` 与光照着色器块改为按需打包，使纯 3DGS 查看器可完全剥离默认 PBR 材质体积。

## Summary

此前 `AppBase` 默认构造 `StandardMaterial` 导致所有应用（包括无光照应用和纯高斯泼溅查看器）均被迫打包标准材质与光照 shader chunks。PR 将默认材质改为 `featureDefaultMaterial` / `AppOptions#defaultMaterial` 按需引入（`featureAll` 保持向后兼容），显着优化纯 3DGS Web 应用的 tree-shaking 体积。

## Project Applicability

- **4dgs-spatial-platform**: 若采用或对标 PlayCanvas 构建纯 Web 3DGS/4DGS 播放器，可显著压缩首屏 JS 包体。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10372 描述：拆分 `#chunks/lit` 与 `#chunks/standard`，点名使 gaussian splat viewers 无需打包 StandardMaterial。
