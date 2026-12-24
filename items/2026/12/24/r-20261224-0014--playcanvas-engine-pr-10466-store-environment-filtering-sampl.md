---
schema_version: 1
id: "r-20261224-0014"
title: "playcanvas/engine PR #10466: Store environment filtering samples in a float texture"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "rendering-optimization", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10466"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10466", "url:https://github.com/playcanvas/engine/pull/10466"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10466: Store environment filtering samples in a float texture

- **ID**: `r-20261224-0014` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10466

## One-Liner

PlayCanvas PR #10466 将环境贴图预滤波样本改存 RGBA32F 单 texel，去掉 RGBA8 打包：每次采样 1 次纹理读取（原 4 次），并修复方向回绕与大贴图 mip 限制。

## Summary

PR #10466 描述：环境贴图滤波从 RGBA8 打包浮点改为 `RGBA32F` 纹理，每个样本（方向与 mip 层级）占一个 texel，用 `texelFetch`/`textureLoad` 读取，单样本纹理读取由 4 次降为 1 次，并删除 JS/GLSL/WGSL 中的打包代码；无效 GGX 样本不再存零后由着色器处理（最粗糙反射层约占一半样本）；样本数改为 uniform 使滤波着色器可共享。修复打包误差：少量样本方向因字节回绕出错、mip 层级被限制在 8（大源超过）；默认光照图仅 0.03% 数值不同，直接滤大源（如 4096x2048）GGX/lambert 平均变化 0.5%–2.6% 且现使用所需 mip。RTX 2070 上 WebGL2 最粗糙反射 0.85→0.43 ms、环境光 1.82→1.27 ms；WebGPU 最粗糙反射 0.95→0.56 ms。

## Project Applicability

- **4dgs-spatial-platform**: 平台若用 PlayCanvas 做 3DGS 场景的环境光/反射（尤其大 equirect 环境图），该 PR 降低滤波开销并修复大贴图 mip 限制与方向误差，可直接受益；移动端收益需实测。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10466): 环境图滤波样本由 RGBA8 打包改为 `RGBA32F` 单 texel，`texelFetch`/`textureLoad` 每样本 1 次读取（原 4 次）；无效 GGX 样本不再存零处理；样本数改为 uniform。
- PR 描述: 修复样本方向字节回绕与大图 mip 限 8 的问题；RTX 2070 WebGL2 最粗糙反射 0.85→0.43 ms、WebGPU 0.95→0.56 ms；默认光照图 0.03% 数值不同。
