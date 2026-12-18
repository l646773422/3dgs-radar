---
schema_version: 1
id: "r-20261218-0084"
title: "sparkjsdev/spark PR #513: Replace ruzstd with zrip for SPZ v4 ZSTD decompression"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.3
target_projects: ["4dgs-spatial-platform"]
tags: ["compression-formats", "ecosystem-tooling"]
url: "https://github.com/sparkjsdev/spark/pull/513"
code_status: "released"
code_url: "https://github.com/sparkjsdev/spark/pull/513"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:513", "url:https://github.com/sparkjsdev/spark/pull/513"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# sparkjsdev/spark PR #513: Replace ruzstd with zrip for SPZ v4 ZSTD decompression

- **ID**: `r-20261218-0084` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/513
- **Code**: https://github.com/sparkjsdev/spark/pull/513 (`released`, license: `MIT`)

## One-Liner

sparkjsdev/spark PR #513 以纯 Rust 无 unsafe 的 `zrip` 替换 `ruzstd` 解码 SPZ v4 ZSTD 流（WASM 体积几乎不变，为流式推送解码 PR #524 铺路）。

## Summary

用 MIT 协议且 `#![forbid(unsafe_code)]` 的 `zrip` 替代 `ruzstd` 进行 SPZ v4 属性流解压，无需 C 工具链即可编译 `spark_rs_bg.wasm`（gzip 体积仅微变 585→588 KB），并将工作区 Rust MSRV 提升至 1.89，直接奠定 PR #524 流式解码的基础。

## Project Applicability

- **4dgs-spatial-platform**: 纯 Rust 无 unsafe 的 `zrip` 是 WebAssembly 端高速 ZSTD 解压（SPZ v4）的优质依赖选择。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #513 描述：以 MIT 且无 unsafe 的 `zrip` 替换 `ruzstd` 解码 SPZ v4，保持免 C 工具链 WASM 构建。
