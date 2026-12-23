---
schema_version: 1
id: "r-20261223-0018"
title: "playcanvas/engine PR #10427: Generate environment lighting from the radiance of a sky"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.9
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10427"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10427", "url:https://github.com/playcanvas/engine/pull/10427"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10427: Generate environment lighting from the radiance of a sky

- **ID**: `r-20261223-0018` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10427

## One-Liner

PlayCanvas 增加从任意天空辐射度生成环境光的内核 EnvLightingGenerator#lightingFromSky，单帧内完成渲染与预滤波，为程序化天空照明铺路。

## Summary

PR #10427 描述：完成天空接口 groundwork（#7530 / V3 tracker #10083），环境照明可从任意天空生成而非仅从纹理，因此程序化天空也能照亮场景。新增内部方法 EnvLightingGenerator#lightingFromSky(sky, target, options)：将天空的 skyRadiance 无模糊渲染到生成器持有的 cubemap，再预滤波到 target，单帧完成；质量选项与 lightingFromTexture 相同，由调用方持有 target 并决定何时重新生成。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR #10427 描述: 新增内部 `EnvLightingGenerator#lightingFromSky(sky, target, options)`，将天空 `skyRadiance` 无模糊渲染到 cubemap 并预滤波到 target，单帧完成。
- PR #10427 描述: 环境照明可从任意天空生成而非仅纹理；质量选项与 `lightingFromTexture` 相同，目标由调用方持有；目前无公开 API 变更。
