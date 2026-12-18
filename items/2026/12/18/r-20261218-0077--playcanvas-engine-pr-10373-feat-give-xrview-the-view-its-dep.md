---
schema_version: 1
id: "r-20261218-0077"
title: "playcanvas/engine PR #10373: feat: Give XrView the view its depth was sensed from, and Quest's depth planes"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10373"
code_status: "released"
code_url: "https://github.com/playcanvas/engine/pull/10373"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10373", "url:https://github.com/playcanvas/engine/pull/10373"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/engine PR #10373: feat: Give XrView the view its depth was sensed from, and Quest's depth planes

- **ID**: `r-20261218-0077` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10373
- **Code**: https://github.com/playcanvas/engine/pull/10373 (`released`, license: `MIT`)

## One-Liner

playcanvas/engine PR #10373 暴露 Quest 深度缓冲非标准 `depthNear/depthFar` 平面及深度传感器独立视角变换，打通 MR 真实米制深度遮挡与空间放置。

## Summary

Quest Browser 返回的深度为非线性深度缓冲值（近平面 0.1m、远平面无穷大，`rawValueToMeters=1`），直接乘系数无法得到真实米制距离；此外深度传感器位姿常与渲染眼视角不重合。PR 在 `XrView` 新增 `depthNear`、`depthFar`、`depthProjectionMatrix` 与 `depthWorldTransform`，完整支持 Quest 与标准线性深度设备。

## Project Applicability

- **4dgs-spatial-platform**: 在 Quest MR 透视场景下实现 3DGS/4DGS 与真实房间物体的准确深度遮挡和空间射线交互，必须按此方式处理 Quest 非线性深度与独立深度视角矩阵。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10373 描述：补充 Quest Browser 非线性深度平面 `depthNear/depthFar` 与 `XRViewGeometry` 投影/世界矩阵接口。
