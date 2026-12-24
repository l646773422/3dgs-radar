---
schema_version: 1
id: "r-20261224-0009"
title: "playcanvas/engine PR #10476: Move examples and scripts to Texture#write, and add Texture#getSource(options)"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10476"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10476", "url:https://github.com/playcanvas/engine/pull/10476"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10476: Move examples and scripts to Texture#write, and add Texture#getSource(options)

- **ID**: `r-20261224-0009` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10476

## One-Liner

PlayCanvas PR #10476 纹理数据 API 第 3d 步：示例与脚本迁移到 `Texture#write`，并公开 `Texture#getSource(options)` 读取已写入纹理的 CPU 副本源数据。

## Summary

PR #10476 描述：把示例与引擎脚本从旧纹理 API（`lock`/`unlock`/`setSource`/`upload`）迁至 `Texture#write`；数据纹理填充与纹理同尺寸的数组后写入，canvas 纹理重绘后再写入，HTML 纹理每次绘制写入。`Texture#getSource(options)` 成为取回写入纹理数据的公开方式：按 `mipLevel`/`face`/`layer` 返回上次写入整层的图像、ImageBitmap、canvas 或类型化数组（按引用；纹理不保留 CPU 副本、或仅部分写入/生成/渲染的层返回 null）。四个视频示例仍用旧 API，将在后续步骤迁移；引擎内 glTF 纹理克隆、cubemap 处理器、预滤波 DDS、exporter 与 VAT baker 改用 `getSource`，内部 `getCpuLevel` 移除。属纹理数据 API #10119 第 3d 步，行为不变。

## Project Applicability

- **4dgs-spatial-platform**: 平台若使用 PlayCanvas 纹理数据 API，`Texture#write` 与 `getSource(options)` 是后续保持 CPU 副本与 WebGPU 兼容的推荐接口；纯示例与 API 整理，按需跟进。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10476): 示例与脚本不再对纹理调用 `lock`/`unlock`/`setSource`/`upload`，改用 `Texture#write`；`Texture#getSource(options)` 按 mipLevel/face/layer 返回写入的源数据（按引用，无 CPU 副本或部分写入时返回 null）。
- PR 描述: 引擎内 glTF 纹理克隆、cubemap 处理器、预滤波 DDS、exporter 与 VAT baker 改用 `getSource()`，内部 `getCpuLevel()` 移除；四次视频示例留待后续迁移；属 #10119 第 3d 步。
