---
schema_version: 1
id: "r-20261224-0010"
title: "playcanvas/engine PR #10475: docs: Fix the custom format example of GSplatContainer"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.6
target_projects: ["4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10475"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10475", "url:https://github.com/playcanvas/engine/pull/10475"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10475: docs: Fix the custom format example of GSplatContainer

- **ID**: `r-20261224-0010` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10475

## One-Liner

PlayCanvas PR #10475 修正 GSplatContainer 自定义格式文档示例：按现行 GSplatFormat 读取函数定义 `getCenter/getColor/getScale/getRotation`，并更正旋转顺序为 (w,x,y,z)。

## Summary

PR #10475 为纯文档修复：`GSplatContainer` 文档中的自定义格式示例仍给 `splatCenter/splatColor/splatScale/splatRotation` 赋值，但自 #8412 起 `GSplatFormat` 读取代码必须定义函数，导致示例在 WebGL2 与 WebGPU 上均无法编译渲染。示例改为在 GLSL 与 WGSL 中定义 `getCenter/getColor/getScale/getRotation`，单位旋转写作 `(1,0,0,0)` 并说明 `(w,x,y,z)` 顺序（旧值 `(0,0,0,1)` 实际为绕 Z 半周）；`GSplatFormat.createDefaultFormat` 文档把 `dataRotation` 顺序由 xyzw 更正为 wxyz。无代码改动。

## Project Applicability

- **4dgs-spatial-platform**: 平台若编写自定义 GSplatFormat/GSplatContainer 读取着色器，注意读取函数签名与四元数 wxyz 顺序；旧文档示例无法编译，可直接对照修复后的示例。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10475): `GSplatContainer` 自定义格式示例仍赋值 `splatCenter/splatColor/splatScale/splatRotation`，自 #8412 起读取代码须定义函数，示例在 WebGL2/WebGPU 均无法编译渲染。
- PR 描述: 示例改为在 GLSL 与 WGSL 定义 `getCenter/getColor/getScale/getRotation`，单位旋转写作 `(1,0,0,0)` 并说明 `(w,x,y,z)`；`createDefaultFormat` 文档 `dataRotation` 顺序由 xyzw 更正为 wxyz；仅文档改动。
