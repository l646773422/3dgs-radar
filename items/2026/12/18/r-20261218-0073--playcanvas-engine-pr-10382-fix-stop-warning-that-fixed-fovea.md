---
schema_version: 1
id: "r-20261218-0073"
title: "playcanvas/engine PR #10382: fix: Stop warning that fixed foveation is ignored with MSAA on WebGPU"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10382"
code_status: "released"
code_url: "https://github.com/playcanvas/engine/pull/10382"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10382", "url:https://github.com/playcanvas/engine/pull/10382"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/engine PR #10382: fix: Stop warning that fixed foveation is ignored with MSAA on WebGPU

- **ID**: `r-20261218-0073` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10382
- **Code**: https://github.com/playcanvas/engine/pull/10382 (`released`, license: `MIT`)

## One-Liner

playcanvas/engine PR #10382 证实 Quest 3 WebGPU 下固定注视点渲染可与 4x MSAA 共存并将 GPU 帧耗时从 23.0ms 砍半至 11.0ms（WebGL+MSAA 下则无效）。

## Summary

PR 澄清并修正了 `XrManager#fixedFoveation` 的 MSAA 告警逻辑：WebGL 下引擎渲染至私有 MSAA 缓冲再拷贝到 XR 层导致注视点失效（Quest 3 90Hz 实测 0/0.5/1 均为 22.1ms）；而 WebGPU 渲染通道直接将 MSAA 解析至 XR 层纹理，实测 GPU 时间由 23.0ms（foveation=0）降至 15.5ms（0.5）与 11.0ms（1.0）。

## Project Applicability

- **4dgs-spatial-platform**: 极为关键的 Quest 3 WebXR 实测数据：WebGL2 后端若要启用固定注视点渲染必须关闭默认 MSAA（`antialias: false`），而迁移至 WebGPU 后可同时保留 MSAA 并获得 >2x GPU 填充率节省。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10382 实测（Quest 3, Quest Browser 158, 90Hz）：WebGL+MSAA 始终 22.1ms；WebGPU+MSAA 随 foveation 0/0.5/1 分别耗时 23.0/15.5/11.0ms。
