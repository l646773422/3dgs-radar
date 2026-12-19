---
schema_version: 1
id: "r-20261219-0007"
title: "mrdoob/three.js PR #36041: Renderers: Improve backgroundBlurriness with BackgroundBlurGenerator."
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.1
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "rendering-optimization", "web-xr-webgpu"]
url: "https://github.com/mrdoob/three.js/pull/36041"
code_status: "released"
code_url: "https://github.com/mrdoob/three.js/pull/36041"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:576201#pr:36041", "url:https://github.com/mrdoob/three.js/pull/36041"]
related_ids: []
sources: ["github_repo:mrdoob/three.js@2026-12-19"]
first_seen: "2026-12-19T02:07:21Z"
last_seen: "2026-12-19T02:07:21Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# mrdoob/three.js PR #36041: Renderers: Improve backgroundBlurriness with BackgroundBlurGenerator.

- **ID**: `r-20261219-0007` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/mrdoob/three.js/pull/36041
- **Code**: https://github.com/mrdoob/three.js/pull/36041 (`released`, license: `MIT`)

## One-Liner

mrdoob/three.js PR #36041 新增 `BackgroundBlurGenerator` 与 `CubeMapGenerator`，在 WebGL 与 WebGPU 渲染器中以角高斯模糊替代 PMREM 粗糙度查表来渲染 `Scene.backgroundBlurriness`。

## Summary

此前 Three.js 的 `Scene.backgroundBlurriness` 直接按粗糙度采样 PMREM，存在 GGX 瓣形伪影、明显 mip 跳变与太阳斑块问题。该 PR 从双渲染器 `PMREMGenerator` 中抽离公共的 `src/extras/CubeMapGenerator.js`（+268/-0），并新增 `src/extras/BackgroundBlurGenerator.js`（+295/-0，最大单面尺寸 `MAX_SIZE = 256`，源环境采集尺寸 256–512）：在模糊度变化时以角高斯核将环境贴图烘焙至 16–256 px 立方体贴图并以三次 B 样条采样，使 `PMREMGenerator` 专注 GGX 过滤。按 PR 说明，Apple M5 WebGL 每次模糊度变更烘焙耗时约 1–12 ms，静态展示阶段零每帧烘焙开销。

## Project Applicability

- **4dgs-spatial-platform**: 同时惠及 WebGL2 与 WebGPU 渲染器：在 3DGS/4DGS 空间展台中使用模糊 HDR 环境背景烘托主体时，可消除 PMREM 块状光斑伪影且静态帧无额外 GPU 开销，但需注意避免每帧连续动画修改 `backgroundBlurriness` 以防移动端/头显触发重烘焙掉帧。

## Verification & Evidence

- **Read Depth**: `deep`
- github_pr_diff (`src/extras/BackgroundBlurGenerator.js`, +295/-0): 新增独立角高斯环境模糊生成器（`MAX_SIZE = 256`, `MIN_SOURCE_SIZE = 256`, `MAX_SOURCE_SIZE = 512`）。
- github_pr_diff (`src/extras/CubeMapGenerator.js`, +268/-0): 从 WebGL 与 WebGPU 的 `PMREMGenerator` 中抽离立方体渲染目标与纹理拷贝逻辑，保持 PMREM 输出像素一致。
- PR #36041 说明: WebGL 在 Apple M5 上仅在模糊度变化时烘焙 1–12 ms，纹理与模糊度不变时零重烘焙开销。
