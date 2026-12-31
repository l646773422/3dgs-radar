---
schema_version: 1
id: "r-20261231-0034"
title: "XGRIDS LCC Web SDK v0.6.9 Adds Ghost Clipping Styles and Fixes Mali GPU Rendering"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.2
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization", "ecosystem-tooling"]
url: "https://radiancefields.com/xgrids-lcc-web-sdk-v0-6-9-adds-ghost-clipping-styles"
code_status: "not_applicable"
code_url: null
license: "Proprietary (XGRIDS SDK license)"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/xgrids-lcc-web-sdk-v0-6-9-adds-ghost-clipping-styles"]
related_ids: []
sources: ["bot_search@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# XGRIDS LCC Web SDK v0.6.9 Adds Ghost Clipping Styles and Fixes Mali GPU Rendering

- **ID**: `r-20261231-0034` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/xgrids-lcc-web-sdk-v0-6-9-adds-ghost-clipping-styles

## One-Liner

XGRIDS LCC Web SDK v0.6.9 为浏览器端 LCC/LCC2 高斯泼溅 SDK 增加 box/prism 裁剪的 ghost 半透明显示样式，CesiumJS 包改用整数纹理（需 Cesium 1.131+）并修复 Mali GPU 渲染、Cesium 球谐环境数据错位与新版 Three.js 兼容问题。

## Summary

XGRIDS LCC Web SDK v0.6.9（Radiance Fields 2026-12-30 报道）：浏览器端渲染 LCC/LCC2 高斯泼溅场景的 SDK，自 v0.6.3 支持 WebXR，现以 Three.js 与 CesiumJS 两个 npm 包发布（专有 SDK 许可）。新增 box/prism 裁剪的 style 选项：默认 discard 移除裁剪区，ghost 以半透明蓝色剪影显示被裁剪结构且光线投射与碰撞仍视为已裁剪；支持 LCC2 与单文件 PLY，传统 LCC 回退 discard 并告警。Cesium 包把浮点纹理换成整数纹理，要求 CesiumJS 1.131+（@cesium/engine 18.3.0），示例默认 msaaSamples=1；修复 Mali GPU 渲染、Cesium 加载 LCC 时球谐环境数据错位、新版 Three.js RenderTarget 视口/像素比变更失效，缓存减少数据拷贝与动态纹理分配。Three.js 包需 three 0.184.0+。

## Project Applicability

- **4dgs-spatial-platform**: 浏览器端高斯 SDK 的裁剪交互（ghost 半透明保留空间结构）与移动 GPU（Mali）兼容修复可供 WebGL/WebXR 渲染器参考；LCC/LCC2 为闭源格式、SDK 专有许可，只作生态与实现思路观察。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 2026-12-30：LCC Web SDK v0.6.9 为 box/prism 裁剪新增 ghost 样式（半透明蓝色剪影，仍算裁剪，支持 LCC2/PLY）
- 文章：Cesium 包改整数纹理、需 CesiumJS 1.131+，修复 Mali GPU、Cesium 球谐环境数据错位、Three.js RenderTarget 兼容；Three.js 包需 0.184.0+，npm 专有许可
