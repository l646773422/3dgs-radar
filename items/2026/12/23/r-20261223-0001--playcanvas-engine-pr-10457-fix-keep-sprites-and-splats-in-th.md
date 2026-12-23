---
schema_version: 1
id: "r-20261223-0001"
title: "playcanvas/engine PR #10457: fix: Keep sprites and splats in their layers when the composition changes"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10457"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10457", "url:https://github.com/playcanvas/engine/pull/10457"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10457: fix: Keep sprites and splats in their layers when the composition changes

- **ID**: `r-20261223-0001` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10457

## One-Liner

PlayCanvas 将 8 类组件的图层跟随逻辑统一为 LayerMembership，修复 scene.layers 替换后 sprite 消失、后加入图层的 splat 不显示的问题。

## Summary

PR #10457 描述：替换 app.scene.layers 时 sprite 会消失，而新增到后续图层组合的 splat 从不出现；原因是 camera、element、gsplat 等 8 个组件各自复制了图层组合跟随代码，其中两份存在缺陷。PR 引入内部类 LayerMembership，统一跟随场景图层组合，各组件只需实现加入/移出单个图层的方法；gsplat 组件也改为复用该类。

## Project Applicability

- **4dgs-spatial-platform**: 平台若参考 PlayCanvas gsplat 组件管理多图层渲染，需注意替换图层组合时的 splat 归属；合并该上游修复即可避免 splat 丢失。

## Verification & Evidence

- **Read Depth**: `deep`
- PR #10457 描述: 替换 `app.scene.layers` 时 sprite 消失、添加到新图层组合的 splat 不出现，8 个组件各自复制图层跟随逻辑且两份有 bug。
- PR diff: 新增 `src/framework/components/layer-membership.js`（+172 行），`src/framework/components/gsplat/component.js` 改为引入并使用 `LayerMembership`。
