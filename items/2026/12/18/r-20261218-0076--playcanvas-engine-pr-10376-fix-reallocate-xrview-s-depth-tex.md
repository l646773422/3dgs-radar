---
schema_version: 1
id: "r-20261218-0076"
title: "playcanvas/engine PR #10376: fix: Reallocate XrView's depth texture when depth on the CPU changes size"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10376"
code_status: "released"
code_url: "https://github.com/playcanvas/engine/pull/10376"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10376", "url:https://github.com/playcanvas/engine/pull/10376"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/engine PR #10376: fix: Reallocate XrView's depth texture when depth on the CPU changes size

- **ID**: `r-20261218-0076` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10376
- **Code**: https://github.com/playcanvas/engine/pull/10376 (`released`, license: `MIT`)

## One-Liner

playcanvas/engine PR #10376 修复 WebGL2 下手机端 CPU 深度纹理尺寸变化时 `texSubImage2D` 越界导致深度上传全失败的问题。

## Summary

当手机 AR 提供 160x90 CPU 深度而初始纹理仅 4x4 时，WebGL2 路径仅更新逻辑尺寸未重新分配 GPU 存储，导致每帧报 `GL_INVALID_VALUE`。PR 仅对 CPU 深度调用 `Texture#resize`，同时保持 Quest GPU 深度外部纹理不被误删。

## Project Applicability

- **4dgs-spatial-platform**: 移动端 WebXR 深度遮挡/合成在 WebGL2 与 WebGPU 双端适配中的实用避坑参考。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10376 描述：Pixel 7a Chrome 159 WebGL2 实测消除每帧 `texSubImage2D` 报错，恢复手机 AR 深度上传。
