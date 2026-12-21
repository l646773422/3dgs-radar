---
schema_version: 1
id: "r-20261221-0008"
title: "SoftIcon Splat Viewer 1.1 WordPress Plugin Adds a Ruler"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://radiancefields.com/softicon-splat-viewer-1-1-adds-measuring-to-wordpress"
code_status: "released"
code_url: "https://wordpress.org/plugins/softicon-splat-viewer/"
license: null
venue: "WordPress Plugin 1.1.0"
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/softicon-splat-viewer-1-1-adds-measuring-to-wordpress"]
related_ids: []
sources: ["radiancefields.com@2026-12-21"]
first_seen: "2026-12-21T02:15:39Z"
last_seen: "2026-12-21T02:15:39Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SoftIcon Splat Viewer 1.1 WordPress Plugin Adds a Ruler

- **ID**: `r-20261221-0008` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/softicon-splat-viewer-1-1-adds-measuring-to-wordpress
- **Code**: https://wordpress.org/plugins/softicon-splat-viewer/ (`released`, license: `unknown`)
- **Venue**: WordPress Plugin 1.1.0

## One-Liner

免费 WordPress 插件 SoftIcon Splat Viewer 1.1.0 新增导览、真实比例尺、裁剪盒与入场飞行动画，支持 SPZ/PLY/SPLAT/KSPLAT/SOG 与 50 个热点。

## Summary

SoftIcon Splat Viewer 1.1.0 是面向 WordPress 的免费 3DGS 查看器区块/短代码插件，新增可选导览、真实尺度标尺、非破坏性裁剪盒与入场飞行动画，并支持 reduced motion。插件支持 `.spz`、`.ply`、`.splat`、`.ksplat` 与 `.sog` 加载及最多 50 个热点，内置 Spark 2.4.0 与 three.js 0.180.0，无 CDN、API key、账户或追踪，要求 WebGL 2。其轻量 Web 部署、测量交互与无构建嵌入方式对 `4dgs-spatial-platform` 的网页展示有参考价值，但不涉及 4DGS 或核心渲染算法改进。

## Project Applicability

- **4dgs-spatial-platform**: 可参考其 WordPress 嵌入、点击加载、真实比例尺测量与热点导览交互，用于 4DGS-Spatial-Platform 的轻量 Web 展示与发布形态；核心渲染依赖 Spark 2.4.0/three.js 0.180.0。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 报道: SoftIcon Splat Viewer 1.1.0 新增 guided tour、真实比例尺、crop box 与 intro fly-in，均为可选功能，并支持 reduced motion。
- 报道: 支持 `.spz`/`.ply`/`.splat`/`.ksplat`/`.sog` 与最多 50 个热点，内置 Spark 2.4.0 与 three.js 0.180.0，需 WebGL 2，且无 CDN/API key/追踪。
