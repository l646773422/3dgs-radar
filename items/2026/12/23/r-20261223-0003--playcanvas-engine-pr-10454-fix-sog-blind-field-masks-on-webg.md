---
schema_version: 1
id: "r-20261223-0003"
title: "playcanvas/engine PR #10454: Fix SOG blind field masks on WebGL"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.9
target_projects: ["4dgs-spatial-platform"]
tags: ["compression-formats", "web-xr-webgpu", "rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10454"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10454", "url:https://github.com/playcanvas/engine/pull/10454"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10454: Fix SOG blind field masks on WebGL

- **ID**: `r-20261223-0003` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10454

## One-Liner

PlayCanvas 修复 WebGL（Windows Chrome/ANGLE D3D11）下 SOG v3 blind 字段解码未掩码、读出高位脏位的问题，WebGPU 不受影响。

## Summary

PR #10454 描述：在 Windows Chrome 的 WebGL/ANGLE D3D11 上，SOG v3 的 blind 字段解码错误，每个 getBlind_<name>() 返回目标字段以及同一 texel 中所有更高位。原因是 GLSL 辅助函数 sogBlindField32()/sogBlindBits() 用 `0xffffffffu >> (32u - bits)` 构造掩码，当 bits 为函数参数时该表达式在所有位上都置 1，导致完全没有掩码；影响非通道高位的 r32u/rg32u/rgba32u 整数字段以及不足 4 字节的 RGBA8 字段，WebGPU/WGSL 路径正确。补丁改为显式 `sogBlindMask(bits) = bits >= 32u ? 0xffffffffu : (1u << bits) - 1u`。

## Project Applicability

- **4dgs-spatial-platform**: 若平台或内部工具使用 PlayCanvas WebGL 路径读取 SOG，应纳入该修复或采用等价安全掩码实现，并覆盖 Windows ANGLE/D3D11 回归测试。

## Verification & Evidence

- **Read Depth**: `deep`
- PR #10454 描述: WebGL on Windows (Chrome, ANGLE on D3D11) 下 SOG v3 blind fields 解码错误，每个 `getBlind_<name>()` 返回值包含同一 texel 中所有更高位，WebGPU (WGSL) 正确。
- PR diff `sogBlind.js`: 原 `0xffffffffu >> (32u - bits)` 在 bits 为函数参数时求值为全 1；新增 `sogBlindMask(uint bits)` 按 `bits >= 32u ? 0xffffffffu : (1u << bits) - 1u` 掩码，函数签名由 +8/-2 行。
- PR 描述: 受影响的整数字段包括 r32u/rg32u/rgba32u，以及窄于 4 字节的 RGBA8 字段。
