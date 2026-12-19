---
schema_version: 1
id: "r-20261219-0004"
title: "mrdoob/three.js PR #36059: Examples: Add `webgpu_baking_lightprobes`."
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 2.7
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/mrdoob/three.js/pull/36059"
code_status: "released"
code_url: "https://github.com/mrdoob/three.js/pull/36059"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:576201#pr:36059", "url:https://github.com/mrdoob/three.js/pull/36059"]
related_ids: []
sources: ["github_repo:mrdoob/three.js@2026-12-19"]
first_seen: "2026-12-19T02:07:21Z"
last_seen: "2026-12-19T02:07:21Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# mrdoob/three.js PR #36059: Examples: Add `webgpu_baking_lightprobes`.

- **ID**: `r-20261219-0004` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/mrdoob/three.js/pull/36059
- **Code**: https://github.com/mrdoob/three.js/pull/36059 (`released`, license: `MIT`)

## One-Liner

mrdoob/three.js PR #36059 为 WebGPU `LightProbeGridVoxelBaker` 增加自发光表面与无光照材质体素烘焙支持，并新增 `webgpu_baking_lightprobes` 示例。

## Summary

该 PR 在 `examples/jsm/lighting/LightProbeGridVoxelBaker.js`（+204/-22）中新增对 `emissive`/`emissiveIntensity`/`emissiveMap`、无光照 `MeshBasicMaterial`/`MeshBasicNodeMaterial` 以及 `voxelizeBoxes()` 自发光项的支持，仅在场景存在自发光体素时按需分配 `RGBA16F` 3D 纹理与累加缓冲，避免无自发光场景的额外显存占用；配套新增 `webgpu_baking_lightprobes` 示例（`16³` 光照探针网格、`64³` 体素、512 光线、4 次反弹、每帧 4 层共 20 帧完成烘焙，无需 `three-mesh-bvh` 依赖）。

## Project Applicability

- **4dgs-spatial-platform**: 面向 Three.js WebGPU 演进的轻量间接漫反射光照探针烘焙参考，后续在 3DGS 与传统网格混合舞台做环境光一致化或实时重光照时可借鉴其懒分配体素缓冲设计。

## Verification & Evidence

- **Read Depth**: `deep`
- github_pr_diff (`examples/jsm/lighting/LightProbeGridVoxelBaker.js`, +204/-22): 引入 `DataUtils`、`MAX_HALF_FLOAT = 65504` 与 `_emissive`，为体素探针烘焙增加自发光材质支持。
- github_pr_diff (`examples/webgpu_baking_lightprobes.html`, +195/-0): 新增 WebGPU 光照探针增量烘焙示例（16^3 探针网格、64^3 体素、20 帧分摊，不依赖 `three-mesh-bvh`）。
