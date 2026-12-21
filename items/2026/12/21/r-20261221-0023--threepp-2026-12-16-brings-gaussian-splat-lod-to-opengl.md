---
schema_version: 1
id: "r-20261221-0023"
title: "threepp 2026-12-16 Brings Gaussian Splat LOD to OpenGL"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.5
target_projects: ["4dgs-spatial-platform"]
tags: ["rendering-optimization", "compression-formats", "ecosystem-tooling"]
url: "https://radiancefields.com/threepp-brings-gaussian-splat-detail-levels-to-opengl"
code_status: "released"
code_url: "https://github.com/markaren/threepp/releases/tag/2026-12-16"
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/threepp-brings-gaussian-splat-detail-levels-to-opengl"]
related_ids: ["r-20261218-0082", "r-20261218-0083"]
sources: ["radiancefields.com@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-21T05:39:06Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# threepp 2026-12-16 Brings Gaussian Splat LOD to OpenGL

- **ID**: `r-20261221-0023` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/threepp-brings-gaussian-splat-detail-levels-to-opengl
- **Code**: https://github.com/markaren/threepp/releases/tag/2026-12-16 (`released`, license: `unknown`)

## One-Liner

threepp 2026-12-16 在 OpenGL 渲染器加入 Gaussian splat 多级细节：SOG 可按屏幕尺寸逐节点选 LOD，300 万 splat 地面视角帧耗时由 27.2 ms 降至 7.4 ms（RTX 5080）。

## Summary

threepp 是遵循 three.js API 的跨平台 C++20 3D 库，提供可移植 OpenGL 后端与独立 Vulkan 延迟渲染器及 PyPI Python 绑定，其 SplatCloud 在两个后端均支持 .ply 与 SOG 扫描。版本 2026-12-16 为 OpenGL 路径加入 Gaussian splat 细节层次（LOD）：SOG 扫描可携带多个细节级，`splats::loadSogWithLod` 将各细节级保留在同一 cloud，`splats::selectLod` 每帧按树节点屏幕尺寸选择细节级并剔除视野外节点，再写入 `SplatCloud::setSubmitRanges`，使 OpenGL 与 Vulkan 共享同一选择策略并支持编辑器与 Python `select_lod`。OpenGL 以实例化四边形加 CPU 深度排序绘制（约 10 ms/百万 splat），文档测试中 300 万 splat SH1 场景在 RTX 5080、1280×720 下：地面视角绘制 0.66M splat，帧耗从 27.2 ms 降至 7.4 ms；俯视视角绘制 1.75M splat，从 27.3 ms 降至 21.1 ms。GL 单 cloud 上限 `maxGlSplats` 为 SH3 下 8.4M splat，`loadSogWithLod` 可选上限并跳过放不下的粗层级；本次还修复镜面/水面/玻璃中 splat 过亮问题。

## Project Applicability

- **4dgs-spatial-platform**: 其 SOG 多细节级存储、按树节点屏幕尺寸选 LOD 与逐帧 submit ranges 策略可直接对照到 Web/WebGL2 渲染器的 LOD 与绘制预算控制；CPU 深度排序仍是 OpenGL 路径主要开销，移动端需评估子集/瓦片排序替代。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 报道 (2026-12-17): threepp 2026-12-16 为 OpenGL 渲染器加入 Gaussian splat LOD，SOG 可含多细节级，`selectLod` 按屏幕尺寸逐树节点选择并写入每帧 submit ranges，与 Vulkan 共享策略。
- 报道: 300 万 splat SH1 场景在 RTX 5080、1280×720 下，地面视角绘制 0.66M splat，帧耗 27.2→7.4 ms；俯视绘制 1.75M splat，帧耗 27.3→21.1 ms；GL 单 cloud 上限 8.4M splat（SH3）。
- 报道: 发布位于 github.com/markaren/threepp/releases/tag/2026-12-16（同时上 PyPI），并修复镜面/水面/玻璃中 splat 过亮问题。
