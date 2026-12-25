---
schema_version: 1
id: "r-20261225-0029"
title: "playcanvas/engine PR #10493: perf: Preprocess shaders in a single pass"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10493"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10493", "url:https://github.com/playcanvas/engine/pull/10493"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10493: perf: Preprocess shaders in a single pass

- **ID**: `r-20261225-0029` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10493

## One-Liner

PlayCanvas PR #10493 将 shader 预处理从反复切片搜索改为单遍读取追加，94/98 着色器场景预处理 205/169 ms→53/46 ms（约 4x），GPU 笔记本 WebGL/WebGPU 场景约 3.5–4.8x 加速。

## Summary

PR #10493（Fixes #10492）描述：旧预处理器每次把已解析指令从 shader 中切出并在余下文本中搜索下一条，导致整个 shader 被复制数百次；新版从头到尾单遍读取，遇到 include 读取后回到原源继续。被移除 block 内的指令只跟踪到结束点而不再求值；`injectDefines` 只访问含待注入 define 的行；`evaluate` 对 `#ifdef NAME` 这类单名提前返回，`stripComments` 在无注释时提前返回。性能：Chrome 159 二核云机软件渲染，lit cube 13.0→3.9 ms、CameraFrame 94 shader 205→53 ms、local lights 98 shader 169→46 ms；笔记本 RTX PRO 2000：lit cube WebGL 6.7→1.6 ms、CameraFrame WebGL 93→27 / WebGPU 78→16 ms、local lights WebGL 88→18 / WebGPU 85→25 ms（约 3.5–4.8x）。

## Project Applicability

- **4dgs-spatial-platform**: 平台若基于 PlayCanvas 启动多材质/多 shader 场景（含 CameraFrame 后处理与本地光照），该单遍预处理器可显著降低首帧前 shader 预处理阻塞；仅改预处理不改渲染结果，升级成本低。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10493): 旧预处理器反复切片并搜索导致 shader 被复制数百次；新版单遍读取、移除 block 内指令只跟踪到结束不再求值，`injectDefines` 只访问待注入 define 行，`evaluate`/`stripComments` 提前返回。
- PR 描述性能: Chrome 159 二核云机 lit cube 13.0→3.9 ms、CameraFrame 94 shader 205→53 ms、local lights 98 shader 169→46 ms；RTX PRO 2000 笔记本 CameraFrame WebGL 93→27 / WebGPU 78→16 ms、local lights WebGL 88→18 ms（约 3.5–4.8x）。
