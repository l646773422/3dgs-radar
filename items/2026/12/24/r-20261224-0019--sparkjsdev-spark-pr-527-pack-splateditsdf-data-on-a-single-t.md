---
schema_version: 1
id: "r-20261224-0019"
title: "sparkjsdev/spark PR #527: Pack SplatEditSdf data on a single texture and re-use them between SplatMeshes"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.8
target_projects: ["4dgs-spatial-platform"]
tags: ["segmentation-editing", "rendering-optimization", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/sparkjsdev/spark/pull/527"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:527", "url:https://github.com/sparkjsdev/spark/pull/527"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# sparkjsdev/spark PR #527: Pack SplatEditSdf data on a single texture and re-use them between SplatMeshes

- **ID**: `r-20261224-0019` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/527

## One-Liner

Spark PR #527 将 SplatEdits 的 SDF 数据拆为共享 `SplatEditsSdfTexture`，多个 SplatMesh 共用一张 SDF 纹理并由 SplatAccumulator 每帧只更新一次，编辑项改为索引访问。

## Summary

PR #527（Fixes #523）描述：把 `SplatEdits` 数据拆为持有 SDF 数据与纹理的 `SplatEditsSdfTexture`，以及持有编辑数据与 uniform 的 `SplatEdits`；SDF 纹理现由多个 SplatMesh 共享，各编辑项索引进入该纹理，而不再让每个 SplatMesh 各自更新自己的 SDF 纹理。`SplatAccumulator` 负责更新 `SplatEditsSdfTexture`，保证每帧只更新一次；`SplatMesh` 仍按需更新自己的 `SplatEdits`，但不再需要逐个纹理上传。`SplatEditsSdfTexture` 由 `src/index.ts` 导出。

## Project Applicability

- **4dgs-spatial-platform**: 平台若用 Spark 做 splat 局部编辑（SDF 选择/位移/着色），升级到含该 PR 的版本可避免每个 SplatMesh 各自上传 SDF 纹理与每帧重复更新；注意 `SplatEdit` 相关 API 有拆分变更，导出新增 `SplatEditsSdfTexture`。

## Verification & Evidence

- **Read Depth**: `deep`
- PR 描述 (#527): 将 `SplatEdits` 拆为 `SplatEditsSdfTexture`（SDF 数据与纹理）和 `SplatEdits`（编辑数据与 uniform）；SDF 纹理在 SplatMesh 间共享、编辑项索引访问，修复 #523。
- PR 描述: `SplatAccumulator` 负责更新 `SplatEditsSdfTexture` 确保每帧一次；`SplatMesh` 仍按需更新自身 `SplatEdits` 但不需单独纹理上传。
- PR diff: `src/SplatEdit.ts` +211/-143、`src/SplatAccumulator.ts` +148/-32、`src/SplatMesh.ts` +23/-42、`src/SparkRenderer.ts` +5/-1；`test/unit/SplatAccumulator.test.ts` +576/-2，新增 `test/unit/stubs.ts`。
