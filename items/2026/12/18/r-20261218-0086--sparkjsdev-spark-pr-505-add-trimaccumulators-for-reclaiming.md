---
schema_version: 1
id: "r-20261218-0086"
title: "sparkjsdev/spark PR #505: Add `trimAccumulators` for reclaiming VRAM of oversized `SplatAccumulators`"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform"]
tags: ["rendering-optimization", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/sparkjsdev/spark/pull/505"
code_status: "released"
code_url: "https://github.com/sparkjsdev/spark/pull/505"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:505", "url:https://github.com/sparkjsdev/spark/pull/505"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# sparkjsdev/spark PR #505: Add `trimAccumulators` for reclaiming VRAM of oversized `SplatAccumulators`

- **ID**: `r-20261218-0086` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/505
- **Code**: https://github.com/sparkjsdev/spark/pull/505 (`released`, license: `MIT`)

## One-Liner

sparkjsdev/spark PR #505 为 `SparkRenderer` 新增 `trimAccumulators()` 方法，支持切换场景或大幅减面后主动回收超大 `SplatAccumulators` 显存。

## Summary

此前切换大场景到小场景后 `SplatAccumulators` 显存不会自动缩容。新增的 `trimAccumulators()` 可在至少经历一次完整更新+排序周期（使 `current` 与 `display` 同步新 `numSplats`）后手动触发，将累加器显存缩回当前实际所需规模。

## Project Applicability

- **4dgs-spatial-platform**: 多舞台/多展厅连续切换场景的 WebXR 平台极易受显存高水位残留影响，显式回收累加器显存是防范移动端 WebGL 上下文丢失的必备实践。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #505 描述：新增 `SparkRenderer#trimAccumulators`，需在场景变更后至少 1 次 update + 1 次 sort 后调用以最大化回收 VRAM。
