---
schema_version: 1
id: "r-20261218-0083"
title: "sparkjsdev/spark PR #526: Fix SH decoding for custom splat encodings during LoD generation"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform"]
tags: ["compression-formats", "rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/sparkjsdev/spark/pull/526"
code_status: "released"
code_url: "https://github.com/sparkjsdev/spark/pull/526"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:526", "url:https://github.com/sparkjsdev/spark/pull/526"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# sparkjsdev/spark PR #526: Fix SH decoding for custom splat encodings during LoD generation

- **ID**: `r-20261218-0083` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/526
- **Code**: https://github.com/sparkjsdev/spark/pull/526 (`released`, license: `MIT`)

## One-Liner

sparkjsdev/spark PR #526 修复构建 LoD 树时自定义 `splatEncoding` 下 SH1–SH3 系数漏乘频带最大值导致的解码缩放错误。

## Summary

当启用 `lod: true` 且使用非默认 `shNMax` 编码时，Spark 逐 splat 与批量读取器均仅除以 127 而漏乘 `shN_max`，导致 Tiny LoD 与 Bhatt LoD 三阶球谐系数全部失真。该 PR 统一由逐 splat getter 按 `(value / 127) * shN_max` 还原并通过 Rust 往返及 LoD 逐比特回归验证。

## Project Applicability

- **4dgs-spatial-platform**: 若在 Spark 中启用 LoD 树配合自定义 SH 量化范围压缩显存，需升级包含此修复的版本以避免色彩视角异常。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #526 描述：修复 `sh1Max/sh2Max/sh3Max` 非 1.0 时 Tiny LoD 与 Bhatt LoD 的 SH 解码错误，单测验证逐比特一致。
