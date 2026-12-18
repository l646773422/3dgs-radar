---
schema_version: 1
id: "r-20261218-0085"
title: "sparkjsdev/spark PR #508: Generate types from spark-rs for Packed-/ExtSplatsResult"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.1
target_projects: ["4dgs-spatial-platform"]
tags: ["compression-formats", "ecosystem-tooling"]
url: "https://github.com/sparkjsdev/spark/pull/508"
code_status: "released"
code_url: "https://github.com/sparkjsdev/spark/pull/508"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:508", "url:https://github.com/sparkjsdev/spark/pull/508"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# sparkjsdev/spark PR #508: Generate types from spark-rs for Packed-/ExtSplatsResult

- **ID**: `r-20261218-0085` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/508
- **Code**: https://github.com/sparkjsdev/spark/pull/508 (`released`, license: `MIT`)

## One-Liner

sparkjsdev/spark PR #508 借助 `tsify` 从 Rust WASM 自动生成强类型 `PackedSplatsResult`/`ExtSplatsResult`，为接入 SOGv3 `extra` 与 `comment` 字段铺路。

## Summary

消除此前 `spark_rs.d.ts` 中大量 `any` 及 worker 手工类型转换，由 `spark-rs` 结构体直接生成 TypeScript 类型定义并泛化 `ChunkDecoder`，为后续安全透传 SOGv3 扩展元数据打下类型基础。

## Project Applicability

- **4dgs-spatial-platform**: 印证 Spark 正在推进 SOGv3 元数据兼容，有助于 Three.js/Spark 与 PlayCanvas SOG 生态互通。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #508 描述：引入 `tsify` 生成强类型解码结果，动机为支持 SOGv3 `extra` 与 `comment` 字段。
