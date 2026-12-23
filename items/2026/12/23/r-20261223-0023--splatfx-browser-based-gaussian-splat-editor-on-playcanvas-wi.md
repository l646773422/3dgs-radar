---
schema_version: 1
id: "r-20261223-0023"
title: "SplatFX: Browser-Based Gaussian Splat Editor on PlayCanvas with WGSL Shader Effects, Rigging and .ply Export"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform"]
tags: ["segmentation-editing", "relighting-appearance", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://radiancefields.com/atlux-developer-releases-splatfx-browser-splat-editor"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/atlux-developer-releases-splatfx-browser-splat-editor"]
related_ids: []
sources: ["radiancefields.com@2026-12-23"]
first_seen: "2026-12-23T05:42:05Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SplatFX: Browser-Based Gaussian Splat Editor on PlayCanvas with WGSL Shader Effects, Rigging and .ply Export

- **ID**: `r-20261223-0023` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/atlux-developer-releases-splatfx-browser-splat-editor

## One-Liner

SplatFX 是基于 PlayCanvas 的浏览器端高斯编辑器：支持套索/颜色分割、SDF 骨骼绑定、WGSL 着色器特效与动画，并导出标准 .ply。

## Summary

Radiance Fields 报道（Dec 22）：Atlux 开发者 Jorge Valle Hurtado 发布 SplatFX，在浏览器中对高斯 splat 进行分割、绑定、动画与重风格化，并导出 .ply（可烘焙着色器特效，也可按组分别导出）。界面分 Segment、Rig、Adjust、Effects、Scene 五个工作区；套索支持加/减/交选择或按颜色选取，选区可保存为命名组；内置 Hologram、Gold、Photocopy、Toon、X-ray、Statue、Points 等滤镜预设和带缓动曲线的动画预设。特效以 WGSL 在着色器层实现、无后处理 pass；骨骼检测结合 MediaPipe 与自研代码，绑定权重由 SDF 体积计算。应用基于 PlayCanvas，演示地址 splatfx.one/demo；内置 Claude Agent 仅限登录管理员；报道未说明开源许可或源码仓库。

## Project Applicability

- **4dgs-spatial-platform**: 可作为 Web 端 splat 编辑/重风格化交互参考：PlayCanvas + WGSL 着色器级特效、选区管理与分组导出思路契合平台浏览器栈；但当前仅演示、无开源与许可信息，先观察。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields (Dec 22, 2026): SplatFX 由 Atlux 开发者 Jorge Valle Hurtado 发布，浏览器内分割/绑定/动画/重风格化高斯 splat，导出标准 .ply（原始或烘焙着色器特效，可选按组导出）。
- 报道: 五工作区 Segment/Rig/Adjust/Effects/Scene；特效以 WGSL 在着色器层运行无后处理 pass；骨骼检测结合 MediaPipe 与自研代码、绑定权重由 SDF 体积计算；基于 PlayCanvas，演示 splatfx.one/demo，未说明开源许可。
