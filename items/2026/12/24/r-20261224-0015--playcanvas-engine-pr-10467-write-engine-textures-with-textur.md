---
schema_version: 1
id: "r-20261224-0015"
title: "playcanvas/engine PR #10467: Write engine textures with Texture#write instead of lock and upload"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.7
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10467"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10467", "url:https://github.com/playcanvas/engine/pull/10467"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10467: Write engine textures with Texture#write instead of lock and upload

- **ID**: `r-20261224-0015` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10467

## One-Liner

PlayCanvas PR #10467 将引擎内部纹理填充（聚类光照、蒙皮骨骼、蓝噪声、粒子、字体图集等）从 lock/unlock/upload 迁至 `Texture#write`，行为不变。

## Summary

PR #10467 描述：将引擎内部通过 `lock()`/`unlock()` 或 `upload()` 填充/重传的纹理迁移至 `Texture#write`，使引擎不再依赖将变为可选遗留特性的旧纹理 API（#10119 第 3a 步，行为不变）。范围包括聚类光照的光照与聚簇纹理、蒙皮骨骼纹理、蓝噪声、粒子纹理、元素与 sprite 默认纹理，以及 canvas 字体图集、mini-stats 图、probe volume 纹理、镜头光晕、SMAA 查找表与高斯 splat 子绘制纹理；字体处理器不再调用 `upload()`；引擎纹理保留默认 CPU 副本以在设备丢失后恢复。高斯 splat 资源仍暂用 lock，由单独 PR 迁移。

## Project Applicability

- **4dgs-spatial-platform**: 与 #10470 同属 PlayCanvas 纹理数据 API 迁移；若平台基于 PlayCanvas 做 WebGPU/WebXR 渲染，跟踪旧 API 移除节奏即可。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10467): 聚类光照、蒙皮、蓝噪声、粒子、默认纹理、字体图集、mini-stats、probe volume、镜头光晕、SMAA 与 splat 子绘制纹理改用 `Texture#write`（#10119 第 3a 步）。
- PR 描述: 字体处理器不再调用 `upload()`；引擎纹理保留默认 CPU 副本以在设备丢失后恢复；高斯 splat 资源暂仍用 `lock()` 由单独 PR 迁移；行为不变。
