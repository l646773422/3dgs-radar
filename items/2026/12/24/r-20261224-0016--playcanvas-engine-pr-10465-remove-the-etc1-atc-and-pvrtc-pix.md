---
schema_version: 1
id: "r-20261224-0016"
title: "playcanvas/engine PR #10465: Remove the ETC1, ATC and PVRTC pixel formats"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.9
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "compression-formats", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10465"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10465", "url:https://github.com/playcanvas/engine/pull/10465"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10465: Remove the ETC1, ATC and PVRTC pixel formats

- **ID**: `r-20261224-0016` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10465

## One-Liner

PlayCanvas PR #10465 移除 WebGPU 不支持的 ETC1/ATC/PVRTC 纹理格式；KTX/DDS 中 ETC1 数据按 ETC2 加载（WebGPU 亦可），并移除相应像素格式常量。

## Summary

PR #10465 描述：移除 WebGPU 不支持的 ETC1、ATC、PVRTC 压缩纹理格式，支持这些格式的设备均支持 ETC2 或 ASTC。以这些格式创建纹理会断言并提示替代格式；KTX/DDS 中的 ETC1 数据与 `etc1` 资源变体按 `PIXELFORMAT_ETC2_RGB` 加载（ETC1 数据是合法 ETC2，现也可在支持 ETC2 的 WebGPU 设备加载）；PVRTC 数据不再支持；含 `pvr` 变体的资产改用设备支持的其他变体或原始文件；Basis 仅转码到 ETC2/ASTC/DXT/RGBA8。移除 `PIXELFORMAT_ETC1`、PVRTC_2BPP/4BPP 与 ATC 常量；Web3D Survey 显示 iOS ETC1 支持 99.93%、PVRTC 95.42%。

## Project Applicability

- **4dgs-spatial-platform**: 平台若使用 PlayCanvas 加载 KTX/DDS 纹理，需避免依赖 PVRTC/ETC1/ATC 常量并检查 `pvr` 资产变体回退；基线能省的资源以 ETC2/ASTC 为准。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10465): 移除 WebGPU 不支持的 ETC1、ATC、PVRTC 格式；创建此类纹理会断言；KTX/DDS 中 ETC1 数据与 `etc1` 变体按 `PIXELFORMAT_ETC2_RGB` 加载，PVRTC 不再支持。
- PR 描述: 含 `pvr` 变体资产改用其他受支持变体或原文件；Basis 仅转码 ETC2/ASTC/DXT/RGBA8；移除 ETC1、PVRTC_2BPP/4BPP 与 ATC 像素格式常量。
