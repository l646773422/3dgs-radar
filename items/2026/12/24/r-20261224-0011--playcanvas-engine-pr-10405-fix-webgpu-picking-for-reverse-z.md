---
schema_version: 1
id: "r-20261224-0011"
title: "playcanvas/engine PR #10405: Fix WebGPU picking for reverse-Z cameras"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.2
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10405"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10405", "url:https://github.com/playcanvas/engine/pull/10405"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10405: Fix WebGPU picking for reverse-Z cameras

- **ID**: `r-20261224-0011` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10405

## One-Liner

PlayCanvas PR #10405 修复 WebGPU 反向 Z 相机拾取：拾取 pass 采用相机活动深度约定，正交相机在 reverse-Z 下换算回线性深度，避免选中更远的盒子。

## Summary

PR #10405 描述：开启 reverse-Z 时拾取器使用相机反转投影，但其 render pass 仍按正向深度清屏与比较，两个覆盖同一像素的盒子会选中较远者；修复在渲染前把拾取 pass 设为相机当前深度约定（与 forward pass 一致），正交相机在 reverse-Z 下把片段深度换算回由近到远线性深度以报告所选表面世界点，透视计算不变（Fixes #10391）。验证：Dawn/Vulkan SwiftShader 上复现两重叠盒子，未修复时选择随 reverse-Z 开关在近/远盒间跳变，修复后稳定近盒；新增透视与正交像素读回测试，相关套件 15 项全过，全量 356 个非 bundle 单测文件 5,498 项通过。

## Project Applicability

- **4dgs-spatial-platform**: 平台若在 WebGPU 上使用 reverse-Z 并做场景/对象拾取（包括正交视图），合并该修复可避免重叠物体拾取到更远者；自研拾取 pass 应同步采用相机当前深度约定。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10405): reverse-Z 下拾取器用反转投影但 render pass 仍按正向深度清屏比较，两重叠盒子选中较远者；修复前将拾取 pass 设为相机活动深度约定。
- PR 描述: 正交相机 reverse-Z 下把片段深度换算为近到远线性深度（Fixes #10391）；Dawn/Vulkan SwiftShader 复现，新增透视/正交像素读回测试，15 项全过，全量 5,498 单测通过。
