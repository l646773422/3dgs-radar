---
schema_version: 1
id: "r-20261223-0007"
title: "playcanvas/engine PR #10445: Remove the RGB16F and RGB32F pixel formats"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.9
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "relighting-appearance", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10445"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10445", "url:https://github.com/playcanvas/engine/pull/10445"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10445: Remove the RGB16F and RGB32F pixel formats

- **ID**: `r-20261223-0007` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10445

## One-Liner

PlayCanvas 移除 RGB16F/RGB32F 像素格式：WebGPU 无三通道浮点格式，WebGL 亦因 3/4 通道尺寸不匹配导致半浮点纹理上传失败，同时修复 GL_RGBA16F KTX 在 WebGL 的加载。

## Summary

PR #10445 描述：WebGPU 不支持三通道浮点格式，而 WebGL 下引擎按 4 通道分配数据、WebGL 却读取 3 通道，导致上传从未正确。PR 移除 PIXELFORMAT_RGB16F 与 PIXELFORMAT_RGB32F，创建时断言并提示替代格式；修复 GL_RGBA16F KTX 在 WebGL 下按字节传递被拒导致纹理为空的问题，并将 GL_RGB16F KTX 展开为 RGBA16F。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR #10445 描述: 移除 PIXELFORMAT_RGB16F/RGB32F；WebGPU 无三通道浮点格式，WebGL 曾按 4 通道 sizing 数据而 WebGL 读取 3 通道，导致数据无法正确上传。
- PR #10445 描述: 修复 GL_RGBA16F KTX 在 WebGL 加载时数据以字节传递被拒、纹理为空的问题；GL_RGB16F KTX 展开为 RGBA16F。
