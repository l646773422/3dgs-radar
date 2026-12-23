---
schema_version: 1
id: "r-20261223-0020"
title: "mrdoob/three.js PR #36113: XRManager: Apply foveation after creating the XR layer"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.5
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/mrdoob/three.js/pull/36113"
code_status: "released"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:576201#pr:36113", "url:https://github.com/mrdoob/three.js/pull/36113"]
related_ids: []
sources: ["github_repo:mrdoob/three.js@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# mrdoob/three.js PR #36113: XRManager: Apply foveation after creating the XR layer

- **ID**: `r-20261223-0020` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/mrdoob/three.js/pull/36113

## One-Liner

three.js 修复 WebGPURenderer XRManager 的 foveation 调用顺序：统一在 XR layer 创建后、动画循环前调用 setFoveation，并在 Quest 3 WebGPU/WebGL2 验证。

## Summary

PR #36113 描述：修复 #33583 引入的回归——此前 WebGPURenderer 的 XRManager.setSession() 在两条 WebGL 路径上都于 layer 创建之前调用 setFoveation()，而 WebGPU 路径完全遗漏该调用。现在两个后端共享 layer 创建之后、动画循环开始之前的单次 setFoveation() 调用，与 WebGLRenderer 的 WebXRManager 调用顺序一致；描述称已在 Quest 3（Meta Browser 158）上用 WebGPU 和 WebGL2 测试。

## Project Applicability

- **4dgs-spatial-platform**: 若平台使用 three.js WebGPURenderer 做 WebXR 立体渲染，foveation 延迟调用会影响 Quest 3 上的立体采样与帧率；升级含该修复的版本或在自研 XRManager 中采用相同调用顺序。

## Verification & Evidence

- **Read Depth**: `deep`
- PR #36113 描述: 修复 #33583 回归——WebGPURenderer 的 XRManager.setSession() 此前在 WebGL 路径于 layer 创建前调用 `setFoveation()`，WebGPU 路径则遗漏该调用。
- PR #36113 diff: 删除两处 layer 创建前的 `this.setFoveation(this.getFoveation())`，在 layer 初始化后统一调用；描述称在 Quest 3 (Meta Browser 158) 的 WebGPU 与 WebGL2 上测试。
