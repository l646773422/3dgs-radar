---
schema_version: 1
id: "r-20261218-0102"
title: "jordan-gibbs/QuasiRay: Ray tracing approximation in your browser. QuasiRay is a real-time WebGPU renderer for Three.js that uses Gaussian splatting to cache lighting on mesh surfaces."
kind: "repo"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "relighting-appearance", "rendering-optimization"]
url: "https://github.com/jordan-gibbs/QuasiRay"
code_status: "released"
code_url: "https://github.com/jordan-gibbs/QuasiRay"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1499550470", "url:https://github.com/jordan-gibbs/QuasiRay"]
related_ids: []
sources: ["github_radar@2026-12-18", "github_radar@2026-12-19", "github_radar@2026-12-20", "github_radar@2026-12-21", "github_radar@2026-12-21", "github_radar@2026-12-22", "github_radar@2026-12-23"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-23T05:42:05Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# jordan-gibbs/QuasiRay: Ray tracing approximation in your browser. QuasiRay is a real-time WebGPU renderer for Three.js that uses Gaussian splatting to cache lighting on mesh surfaces.

- **ID**: `r-20261218-0102` | **Kind**: `repo` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://github.com/jordan-gibbs/QuasiRay
- **Code**: https://github.com/jordan-gibbs/QuasiRay (`released`, license: `MIT`)

## One-Liner

新开源 MIT 项目 QuasiRay（70 stars）：基于 Three.js + WebGPU 的实时光线追踪近似渲染器，利用高斯泼溅在网格表面缓存光照。

## Summary

QuasiRay 使用 TypeScript 与 WebGPU 为 Three.js 实现浏览器端实时近似光追，核心思路是将高斯泼溅用作网格表面的光照缓存结构。

## Project Applicability

- **4dgs-spatial-platform**: 在 Three.js/WebGPU 中混合渲染 3DGS 与传统网格时，其基于高斯缓存表面光照与阴影交互的思路值得持续关注。

## Verification & Evidence

- **Read Depth**: `abstract`
- GitHub Radar 元数据：TypeScript/MIT，70 stars，Three.js WebGPU 实时渲染器结合高斯泼溅光照缓存。
