---
schema_version: 1
id: "r-20261223-0009"
title: "playcanvas/engine PR #10439: Replace RGB8 and SRGB8 textures with RGBA8 and SRGBA8"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "compression-formats", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10439"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10439", "url:https://github.com/playcanvas/engine/pull/10439"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10439: Replace RGB8 and SRGB8 textures with RGBA8 and SRGBA8

- **ID**: `r-20261223-0009` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10439

## One-Liner

PlayCanvas 将 RGB8/SRGB8 纹理创建替换为 RGBA8/SRGBA8，加载时把三通道 8-bit KTX 展开为带不透明 alpha 的 RGBA8，修复 WebGPU 兼容与非 4 倍数宽度的行对齐。

## Summary

PR #10439 描述：引擎不再创建 WebGPU 不支持的 RGB8/SRGB8 纹理，为移除这两种格式做准备。KTX 中三通道 8-bit 文件在加载时展开为 RGBA8/SRGBA8 且 alpha 不透明，现可在 WebGPU 加载，并跳过非 4 倍数宽度行的填充字节；XrView#textureColor 统一为 RGBA8；解析失败或 DDS 不受支持格式生成的空纹理改为 RGBA8。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR #10439 描述: 引擎不再创建 RGB8/SRGB8 纹理；三通道 8-bit KTX 加载时展开为 RGBA8/SRGBA8（alpha 不透明），可在 WebGPU 加载并跳过非 4 倍数宽度行的 padding。
- PR #10439 描述: `XrView#textureColor` 为 RGBA8，解析失败或 DDS 不支持格式的空纹理改为 RGBA8。
