---
schema_version: 1
id: "r-20261218-0071"
title: "playcanvas/engine PR #10386: fix: Copy the camera image on WebGL from the first frame, and keep it out of other draws"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10386"
code_status: "released"
code_url: "https://github.com/playcanvas/engine/pull/10386"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10386", "url:https://github.com/playcanvas/engine/pull/10386"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/engine PR #10386: fix: Copy the camera image on WebGL from the first frame, and keep it out of other draws

- **ID**: `r-20261218-0071` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10386
- **Code**: https://github.com/playcanvas/engine/pull/10386 (`released`, license: `MIT`)

## One-Liner

playcanvas/engine PR #10386 修复 Chrome Android WebGL2 WebXR 相机纹理首帧黑屏及 `getCameraImage` 污染活动纹理单元状态的问题。

## Summary

记录并修复了移动端 Chrome WebGL2 下调用 `getCameraImage` 导致的两个隐蔽状态机陷阱：目标纹理未提前在 GPU 创建引发 256 次帧缓冲错误，以及浏览器隐式绑定相机纹理但未恢复 WebGL 纹理单元状态导致后续绘制串图。该经验同样适用于自研 Three.js/WebGL2 WebXR 相机接入。

## Project Applicability

- **4dgs-spatial-platform**: 移动端 WebGL2 WebXR 开发避坑参考：调用 `getCameraImage` 后务必显式恢复活动纹理单元绑定。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10386 描述：Pixel 7a Chrome 实测修复 WebGL2 `getCameraImage` 首帧拷贝失败与纹理状态污染。
