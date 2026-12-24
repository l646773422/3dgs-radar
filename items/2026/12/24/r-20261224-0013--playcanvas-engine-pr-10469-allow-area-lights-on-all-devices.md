---
schema_version: 1
id: "r-20261224-0013"
title: "playcanvas/engine PR #10469: Allow area lights on all devices"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10469"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10469", "url:https://github.com/playcanvas/engine/pull/10469"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10469: Allow area lights on all devices

- **ID**: `r-20261224-0013` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10469

## One-Liner

PlayCanvas PR #10469 统一各设备面光源开关：移除 Android WebGL 对 `areaLightsEnabled` 的无提示屏蔽及 WebGL1 纹理单元限制，并删除 `supportsAreaLights`。

## Summary

PR #10469 描述：WebGL 在 Android 上忽略 `LightingParams#areaLightsEnabled` 且无提示，而同设备 WebGPU 允许；现统一为相同设置。移除 2021 年为旧 Android 设备加入的屏蔽逻辑、仅适用于 WebGL1 的 8 个及以下纹理单元屏蔽，以及总为 true 的内部 `GraphicsDevice#supportsAreaLights`，并更新 `ParticleSystemComponent` 文档中 WebGL1 要求（如 `OES_texture_float`）。行为变化：启用 `areaLightsEnabled` 的项目在 Android WebGL 上现会渲染面光源（默认仍关闭）；若需在 Android 保持关闭可按平台显式设置。

## Project Applicability

- **4dgs-spatial-platform**: 若平台在移动端/Android 上使用 PlayCanvas 面光源并依赖旧的自动关闭行为，升级后需按平台显式设置 `areaLightsEnabled`；对跨 WebGL2/WebGPU 光照一致性有改善。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10469): WebGL 在 Android 上忽略 `LightingParams#areaLightsEnabled` 且无提示而 WebGPU 允许；移除 Android WebGL 屏蔽、8 个及以下纹理单元屏蔽与内部 `supportsAreaLights`。
- PR 描述: 启用 `areaLightsEnabled` 的项目在 Android WebGL 上现会渲染面光源（默认仍关闭）；如需保持关闭应按平台显式设置，另更新 `ParticleSystemComponent` 文档。
