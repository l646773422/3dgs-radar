---
schema_version: 1
id: "r-20261223-0011"
title: "playcanvas/engine PR #10437: Add box projection to Scene#environment"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10437"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10437", "url:https://github.com/playcanvas/engine/pull/10437"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10437: Add box projection to Scene#environment

- **ID**: `r-20261223-0011` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10437

## One-Liner

PlayCanvas 为 Scene#environment 增加盒投影：场景环境反射可对齐房间墙面，盒子可旋转且天空捕捉点可在盒内任意位置。

## Summary

PR #10437 描述：单个房间场景可一次设置盒投影让环境反射对齐墙面，而不必逐材质设置；这是天空重设计（#7530 / V3 tracker #10083）的第三个公开部分，继 Scene#environment 与 Scene#background 之后。属性含义与 Scene#background 相同，两者可共享同一个盒子；现有应用渲染结果不变。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR #10437 描述: 为 `Scene#environment` 增加世界空间盒投影，使单房间场景的环境反射对齐墙面；盒子可旋转，天空捕捉点可位于盒内任意位置。
- PR #10437 描述: 天空重设计第三部分（#7530、#10083），继 `Scene#environment` 与 `Scene#background` 后；两属性可共享同一盒子，现有应用渲染不变。
