---
schema_version: 1
id: "r-20261219-0005"
title: "mrdoob/three.js PR #36061: Addons: Remove `ProgressiveLightMap`."
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 2.6
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "ecosystem-tooling"]
url: "https://github.com/mrdoob/three.js/pull/36061"
code_status: "released"
code_url: "https://github.com/mrdoob/three.js/pull/36061"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:576201#pr:36061", "url:https://github.com/mrdoob/three.js/pull/36061"]
related_ids: []
sources: ["github_repo:mrdoob/three.js@2026-12-19"]
first_seen: "2026-12-19T02:07:21Z"
last_seen: "2026-12-19T02:07:21Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# mrdoob/three.js PR #36061: Addons: Remove `ProgressiveLightMap`.

- **ID**: `r-20261219-0005` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/mrdoob/three.js/pull/36061
- **Code**: https://github.com/mrdoob/three.js/pull/36061 (`released`, license: `MIT`)

## One-Liner

mrdoob/three.js PR #36061（破坏性变更）未经弃用周期直接移除 WebGL 版 `ProgressiveLightMap` 插件与对应示例，仅保留 WebGPU 版 `ProgressiveLightMapGPU`。

## Summary

该 PR 彻底删除 `examples/jsm/misc/ProgressiveLightMap.js`（-370 行）、`examples/jsm/Addons.js` 中的导出入口以及 `examples/webgl_shadowmap_progressive.html`（-256 行），并同步移除 `ProgressiveLightMapGPU.js` 注释中指向 WebGL 版本的引用。WebGPU 版 `ProgressiveLightMapGPU` 不受影响，但依赖 WebGL2 渐进式光照贴图烘焙的上层应用升级 Three.js 时需注意此破坏性移除。

## Project Applicability

- **4dgs-spatial-platform**: 作为纯 WebGL2/WebXR 的 Three.js 生态升级避坑提醒：升级新版 Three.js 时切勿引用已移除的 `three/addons/misc/ProgressiveLightMap.js`。

## Verification & Evidence

- **Read Depth**: `deep`
- github_pr_diff (`examples/jsm/misc/ProgressiveLightMap.js`, +0/-370; `examples/jsm/Addons.js`, +0/-1): 移除公共导出的 WebGL 版 `ProgressiveLightMap` 实现。
- github_pr_diff (`examples/jsm/misc/ProgressiveLightMapGPU.js`, +0/-1; `examples/webgl_shadowmap_progressive.html`, +0/-256): 移除 WebGL 渐进阴影示例与互引，保留 WebGPU 版本。
