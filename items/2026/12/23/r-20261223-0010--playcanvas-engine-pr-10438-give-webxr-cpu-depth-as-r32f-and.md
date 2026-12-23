---
schema_version: 1
id: "r-20261223-0010"
title: "playcanvas/engine PR #10438: Give WebXR CPU depth as R32F and remove A8, L8 and LA8 formats"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.3
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10438"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10438", "url:https://github.com/playcanvas/engine/pull/10438"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10438: Give WebXR CPU depth as R32F and remove A8, L8 and LA8 formats

- **ID**: `r-20261223-0010` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10438

## One-Liner

PlayCanvas 将 WebXR CPU 深度统一为 R32F 纹理（替代 LA8 并移除 A8/L8/LA8），修复 unsigned-short CPU 深度写入并支持线性滤波。

## Summary

PR #10438 描述：手机等设备提供的 CPU 深度现改为 R32F 纹理而非 LA8，从而可移除 WebGPU 不支持的 LA8、L8、A8 格式。浏览器提供的 CPU 深度为 16-bit 整数或浮点，XrView#textureDepth 统一为 PIXELFORMAT_R32F、深度存于红色通道；Quest 等 GPU 深度路径不变。此前 unsigned-short 深度被映射到不可从 CPU 写入的 depth 格式，现可正常工作；当设备支持 textureFloatLinear 时 CPU 深度可线性滤波。示例 ar-camera-depth 的 GLSL/WGSL 着色器同步简化为直接读取 value.r。

## Project Applicability

- **4dgs-spatial-platform**: 移动端浏览器 WebXR AR 深度合成若使用 PlayCanvas，可直接依赖统一 R32F 深度与线性滤波；对平台在手机端做真实感遮挡/深度合成有参考价值。

## Verification & Evidence

- **Read Depth**: `deep`
- PR #10438 描述: 手机等提供的 CPU WebXR 深度改为 `R32F` 纹理（深度在红通道），替代 `LA8`，并可移除 `LA8`/`L8`/`A8` 格式；Quest 等 GPU 深度路径不变。
- PR #10438 描述: `unsigned-short` 格式 CPU 深度此前被映射到 depth 格式而无法从 CPU 写入，现已修复；设备支持 `textureFloatLinear` 时 CPU 深度可线性滤波。
- PR diff: `src/framework/xr/xr-view.js` (+79/-40)；示例 `ar-camera-depth` 的 GLSL/WGSL 片元着色器删除 `DEPTH_PACKED` 的 RA 双字节解码，统一读取 `value.r`。
