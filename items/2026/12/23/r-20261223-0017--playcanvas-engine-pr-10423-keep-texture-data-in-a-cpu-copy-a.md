---
schema_version: 1
id: "r-20261223-0017"
title: "playcanvas/engine PR #10423: Keep texture data in a CPU copy and write it with Texture#write"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10423"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10423", "url:https://github.com/playcanvas/engine/pull/10423"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10423: Keep texture data in a CPU copy and write it with Texture#write

- **ID**: `r-20261223-0017` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10423

## One-Liner

PlayCanvas V3 纹理数据 API 第 1b 步：纹理数据存入可选 CPU 副本并通过 Texture#write 立即上传，统一 WebGL/WebGPU 上传路径。

## Summary

PR #10423 描述：纹理存储模型切换到 V3 纹理数据 API（#10119 第 1b 步）：纹理数据保存在可选 CPU 副本中，并通过 Texture#write 立即上传到 GPU；现有纹理 API 重建在其上，WebGL 与 WebGPU 原有的独立上传路径被移除。写入纹理的数据按引用保存在 CPU 内存，以便上下文丢失或格式变化后重建纹理时重新写入。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR #10423 描述: 切换纹理存储模型到 V3 纹理数据 API（#10119 step 1b）：数据保存在可选 CPU 副本，通过 `Texture#write` 立即上传。
- PR #10423 描述: 现有纹理 API 重建在其上，移除 WebGL 与 WebGPU 分离的上传路径；数据按引用保留以支持上下文丢失或格式变化后的重建。
