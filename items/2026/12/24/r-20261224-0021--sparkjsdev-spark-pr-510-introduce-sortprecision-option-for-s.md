---
schema_version: 1
id: "r-20261224-0021"
title: "sparkjsdev/spark PR #510: Introduce `sortPrecision` option for SparkRenderer for float16 sorting"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform"]
tags: ["rendering-optimization", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/sparkjsdev/spark/pull/510"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:510", "url:https://github.com/sparkjsdev/spark/pull/510"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# sparkjsdev/spark PR #510: Introduce `sortPrecision` option for SparkRenderer for float16 sorting

- **ID**: `r-20261224-0021` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/510

## One-Liner

Spark PR #510 为 SparkRenderer 新增 `sortPrecision: 16 | 32` 选项以重新启用 float16 深度排序；仅 CPU 排序阶段更快，读回带宽与显存占用不变。

## Summary

PR #510 描述：Spark 0.x 默认 float16 排序并提供 `sort32` 开关，2.x 默认 32 位排序但移除了 16 位路径；本 PR 在 `SparkRenderer` 上新增 `sortPrecision?: 16 | 32` 供用户选择启用 float16 排序，大部分 float16 排序代码仍在故重新引入相对直接。重要限制：读回缓冲仍为每 splat 32 位，因此对读回带宽与显存占用没有收益，只有 CPU 排序本身更快；由于深度现在是 accumulator generate 调用期间的附件，必须保持一个像素对应一个 splat，无法像 Spark 0.x 那样把两个 splat 的深度度量打包进一个像素，且 RG8 附件在多数设备不可读。作者尝试过在 attachment 与 RGBA8 间压缩、或 worker 内先压缩 Uint32Array 等方案，整体更慢或未纳入；也未观察到类似 #327 的 SIMD 显著加速。

## Project Applicability

- **4dgs-spatial-platform**: 平台若在移动端/头显用 Spark 渲染大量 splat，可实测 `sortPrecision: 16` 对 CPU 排序耗时的收益；但读回仍是 32 位，且需验证动态/大场景下 16 位深度排序的视觉稳定性，不要期待带宽或显存下降。

## Verification & Evidence

- **Read Depth**: `deep`
- PR 描述 (#510): Spark 2.x 默认 32 位排序且移除了 16 位路径；新增 `SparkRenderer` 的 `sortPrecision?: 16 | 32` 可选启用 float16 排序。
- PR 描述: 读回缓冲仍为每 splat 32 位，因此无读回带宽/显存收益，仅 CPU 排序更快；深度为 accumulator generate 的附件，一像素必须对应一 splat，无法打包两个深度度量，RG8 附件多数设备不可读。
- PR diff: `src/SparkRenderer.ts` +19/-8（`sortPrecision?: 16 | 32`）；`rust/spark-rs/src/sort.rs` readback `Vec<u16>`→`Vec<u32>`；`src/worker.ts` `sortSplats16` readback 改 `Uint32Array`；`splatDefines.glsl` 新增 `uintToVec2`/`floatToVec2`。
