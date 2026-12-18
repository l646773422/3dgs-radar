---
schema_version: 1
id: "r-20261218-0091"
title: "mrdoob/three.js PR #36011: WebGLUniforms: Avoid boxed numbers in float uniform caches."
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.5
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization"]
url: "https://github.com/mrdoob/three.js/pull/36011"
code_status: "released"
code_url: "https://github.com/mrdoob/three.js/pull/36011"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:576201#pr:36011", "url:https://github.com/mrdoob/three.js/pull/36011"]
related_ids: []
sources: ["github_repo:mrdoob/three.js@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# mrdoob/three.js PR #36011: WebGLUniforms: Avoid boxed numbers in float uniform caches.

- **ID**: `r-20261218-0091` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/mrdoob/three.js/pull/36011
- **Code**: https://github.com/mrdoob/three.js/pull/36011 (`released`, license: `MIT`)

## One-Liner

mrdoob/three.js PR #36011 拆分浮点 uniform 缓存数组字面量以保持 V8 `PACKED_DOUBLE` 元素类型，实测 WebXR 场景每帧堆分配由 65 kB 降至 27 kB（mat4 归零）。

## Summary

由于 Three.js `SingleUniform` 此前用同一个数组字面量 `[]` 初始化布尔与浮点缓存，V8 存入 bool 后会将所有实例降级为通用对象数组，导致每次写入 `mat4` 都在堆上分配 16 个装箱浮点对象。拆分子面量后保持双精度数组，实测约 200 draw 的 Chrome WebXR 场景中 `setValueM4` 每帧分配从 37 kB 归零、渲染器总分配从 65 kB 降至 27 kB，基准 400 万次调用耗时由 550ms 降至 330ms 且稳态零 GC 回收。

## Project Applicability

- **4dgs-spatial-platform**: 对 72/90Hz WebXR 渲染循环消除主线程微 GC 卡顿极具价值，升级 Three.js 即可直接受益，自研 WebGL2 渲染器也应遵循相同 V8 数组类型隔离原则。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #36011 实测：Chrome WebXR 200 draw 场景 `setValueM4` 分配 37 kB→0、渲染器总分配 65→27 kB/帧；4M 次调用 550→330ms 且稳态 0 次 scavenge。
