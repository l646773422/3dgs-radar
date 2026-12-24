---
schema_version: 1
id: "r-20261224-0012"
title: "playcanvas/engine PR #10470: Write gaussian splat resource textures with Texture#write instead of lock"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.5
target_projects: ["4dgs-spatial-platform"]
tags: ["compression-formats", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10470"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10470", "url:https://github.com/playcanvas/engine/pull/10470"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10470: Write gaussian splat resource textures with Texture#write instead of lock

- **ID**: `r-20261224-0012` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10470

## One-Liner

PlayCanvas PR #10470 将高斯 splat 资源纹理（未压缩 PLY、glTF KHR_gaussian_splatting、SOG、压缩 PLY）从 lock/unlock 迁至 `Texture#write`，行为与 CPU 副本保持不变。

## Summary

PR #10470 描述：把高斯 splat 资源从 `lock()`/`unlock()` 迁到 `Texture#write`，是引擎最后使用旧纹理 API 填充纹理的代码（#10119 第 3b 步）。`GSplatResource`（未压缩 PLY、glTF `KHR_gaussian_splatting`、解压 PLY 或 SOG）改由自身填充数组后写入颜色、变换与球谐纹理；`GSplatCompressedResource`（压缩 PLY）同样写入打包数据、球谐与分块纹理；`GSplatStreams#createTextureData` 按格式类型分配整张纹理的数组后填充写入。纹理数据内容与 CPU 副本保留方式与之前一致，行为不变。

## Project Applicability

- **4dgs-spatial-platform**: 平台若基于 PlayCanvas 加载 SOG/压缩 PLY 等 splat 资源，这是后续纹理数据 API 移除旧 lock 路径的前提；可跟踪其对 splat 纹理写入路径的改动以评估 WebGPU 兼容与显存/CPU 副本策略。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10470): `GSplatResource`（未压缩 PLY、glTF `KHR_gaussian_splatting`、解压 PLY 或 SOG）与 `GSplatCompressedResource`（压缩 PLY）改由填充自身数组后经 `Texture#write` 写入颜色/变换/球谐/分块纹理。
- PR 描述: `GSplatStreams#createTextureData` 按纹理格式类型分配整张纹理数组再填充写入；是引擎最后使用旧 lock 路径之处（#10119 第 3b 步），纹理数据与 CPU 副本保留不变。
