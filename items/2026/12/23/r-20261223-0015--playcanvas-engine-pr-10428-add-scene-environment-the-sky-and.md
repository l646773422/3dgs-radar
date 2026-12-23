---
schema_version: 1
id: "r-20261223-0015"
title: "playcanvas/engine PR #10428: Add Scene#environment, the sky and brightness the scene is lit by"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.1
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10428"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10428", "url:https://github.com/playcanvas/engine/pull/10428"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10428: Add Scene#environment, the sky and brightness the scene is lit by

- **ID**: `r-20261223-0015` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10428

## One-Liner

PlayCanvas 新增 Scene#environment 独立环境照明槽，支持 ImageSky 预滤波环境光与可选锐利 cubemap，替换纹理不重建着色器。

## Summary

PR #10428 描述：天空重设计第一部分，场景环境照明获得独立槽位，与背后绘制的天空解耦；现有应用渲染不变。Scene#environment 保存照亮材质的环境天空、亮度与旋转但不绘制任何内容；ImageSky 由预滤波环境照明和可选锐利 cubemap 构成并公开，其纹理或天空可随时替换，仅当天空的 shader 改变时才重建着色器。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR #10428 描述: `Scene#environment` 保存照亮材质的环境天空及亮度/旋转但不绘制；`ImageSky` 由预滤波环境照明与可选锐利 cubemap 组成并公开。
- PR #10428 描述: 天空纹理或天空对象可随时替换，仅当 sky 的 shader 变化时重建着色器；为天空重设计第一部分（#7530、#10083）。
