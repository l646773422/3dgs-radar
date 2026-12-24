---
schema_version: 1
id: "r-20261224-0020"
title: "sparkjsdev/spark PR #529: Detect file type correctly when fileBytes is a view into a larger buffer"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.3
target_projects: ["4dgs-spatial-platform"]
tags: ["compression-formats", "ecosystem-tooling"]
url: "https://github.com/sparkjsdev/spark/pull/529"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:529", "url:https://github.com/sparkjsdev/spark/pull/529"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# sparkjsdev/spark PR #529: Detect file type correctly when fileBytes is a view into a larger buffer

- **ID**: `r-20261224-0020` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/529

## One-Liner

Spark PR #529 修复 `getSplatFileType` 对缓冲区视图的魔数检测：改用 `byteOffset/byteLength` 构造 DataView 并提前处理不足 4 字节输入，子数组形式的 .rad/.spz 现可正确识别。

## Summary

PR #529 描述：`getSplatFileType` 仅用 `fileBytes.buffer` 构造 DataView，读取的是底层 ArrayBuffer 起始处而非传入数组起点；当 `fileBytes` 是更大缓冲区的视图（如 bundle 的 `subarray()` 或对象池 Node `Buffer`）时检测返回 undefined 或错误类型。它影响 `PagedSplats`（有 fileBytes 无 fileType）与 `transcodeSpz`，导致以子数组传入的合法 `.rad`/`.spz` 未被识别。另：输入短于 4 字节时抛 `RangeError` 而非像其他未知输入返回 undefined。修复以 `fileBytes.byteOffset` 与 `byteLength` 构造视图并提前处理短输入，同时保护 gzip 分支。新增 `test/unit/SplatLoader.test.ts` 覆盖 PLY、RAD、SPZ v4 与 gzip SPZ 的独立数组及非零偏移视图；主分支失败的偏移与短输入用例在修复后通过，`npm test` 177 项通过、lint 干净。

## Project Applicability

- **4dgs-spatial-platform**: 平台若把多个 splat 资产打包进单个 buffer 再切片传给 Spark（或使用 Node Buffer 池化读取），该修复可避免 .rad/.spz 误判；自研加载器也应以 `byteOffset/byteLength` 取魔数并处理短输入。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#529): `getSplatFileType` 仅从 `fileBytes.buffer` 构造 DataView，对子数组/池化 Buffer 读取错误偏移；影响 `PagedSplats` 与 `transcodeSpz`，短于 4 字节输入抛 RangeError。
- PR 描述: 修复用 `byteOffset` 与 `byteLength` 构造视图并提前处理短输入，gzip 分支加同样长度检查；新增 `test/unit/SplatLoader.test.ts` 覆盖 PLY/RAD/SPZ v4/gzip SPZ 独立数组与非零偏移视图，`npm test` 177 通过。
