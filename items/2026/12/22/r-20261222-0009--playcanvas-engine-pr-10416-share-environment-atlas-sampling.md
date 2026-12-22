---
schema_version: 1
id: "r-20261222-0009"
title: "playcanvas/engine PR #10416: Share environment atlas sampling in one shader chunk"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["4dgs-spatial-platform"]
tags: ["rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10416"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10416", "url:https://github.com/playcanvas/engine/pull/10416"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10416: Share environment atlas sampling in one shader chunk

- **ID**: `r-20261222-0009` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10416

## One-Liner

PlayCanvas 将环境图集采样合并为单一 `envAtlasSamplePS` 着色器片段（GLSL/WGSL），统一 ambient/level/blur/reflection 四个函数，粗糙反射由三次采样降为两次且渲染结果不变。

## Summary

PlayCanvas engine PR #10416 是 sky 接口工作的第一步，新增共享着色器片段 `envAtlasSamplePS`（同时提供 GLSL 与 WGSL），封装 `envAtlasAmbient`、`envAtlasLevel`、`envAtlasBlur` 与 `envAtlasReflection` 四个函数，替换 lit ambient、图集反射、HQ cubemap+atlas 混合、天空背景与水面脚本 sky reflection 各自的图集数学实现。函数接收世界方向并在内部处理翻转，采样 level 0 并用 `{envAtlasDecode}` 定义解码。性能上粗糙反射（roughness level 1 及以上）由三次图集读取降为两次，PR 称 WebGL2/WebGPU 帧结果与 main-v3 一致。

## Project Applicability

- **4dgs-spatial-platform**: 环境图集 IBL 是 3DGS 场景重光照/反射合成的底层能力；共享 chunk 与 GLSL/WGSL 双后端实现可减少自定义材质迁移成本，关注天空接口后续是否提供 splat 材质可用的阴影/环境光接口。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10416 描述: 新增 `envAtlasSamplePS` 片段（GLSL 与 WGSL），包含 `envAtlasAmbient`、`envAtlasLevel`、`envAtlasBlur`、`envAtlasReflection` 四个函数，统一所有环境图集读取。
- PR #10416: lit ambient、图集反射、HQ cubemap+atlas 混合、天空背景与水面脚本改用共享片段；函数内部处理图集翻转并经 `{envAtlasDecode}` 解码；粗糙反射图集读取从三次降为两次。
