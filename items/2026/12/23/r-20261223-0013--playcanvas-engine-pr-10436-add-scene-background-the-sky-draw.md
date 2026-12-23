---
schema_version: 1
id: "r-20261223-0013"
title: "playcanvas/engine PR #10436: Add Scene#background, the sky drawn behind the scene"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10436"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10436", "url:https://github.com/playcanvas/engine/pull/10436"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10436: Add Scene#background, the sky drawn behind the scene

- **ID**: `r-20261223-0013` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10436

## One-Liner

PlayCanvas 新增 Scene#background 独立天空槽（仅绘制不照明），支持亮度、旋转、模糊与世界空间穹顶/盒投影。

## Summary

PR #10436 描述：天空重设计第二部分，绘制在场景后面的天空获得独立槽位，与提供照明的 Scene#environment 解耦；现有应用渲染相同。Scene#background 保存绘制天空及其亮度、旋转、模糊和投影，不参与照明；绘制需 featureBackground。穹顶或盒通过世界空间投影盒定位，捕捉点以盒子空间给出。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR #10436 描述: `Scene#background` 保存绘制天空（亮度/旋转/模糊/投影），不参与照明；绘制需 `featureBackground`。
- PR #10436 描述: 天空重设计第二部分（#7530、#10083）；穹顶或盒由世界空间投影盒定位，捕捉点以盒子空间给出，现有应用渲染不变。
