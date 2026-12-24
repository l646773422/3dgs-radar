---
schema_version: 1
id: "r-20261224-0007"
title: "playcanvas/engine PR #10481: perf: Write USDZ archives without fflate"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform"]
tags: ["compression-formats", "ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10481"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10481", "url:https://github.com/playcanvas/engine/pull/10481"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10481: perf: Write USDZ archives without fflate

- **ID**: `r-20261224-0007` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10481

## One-Liner

PlayCanvas PR #10481 把 ZIP 读写收拢到 `src/core/zip-archive.js`，USDZ 导出改用内置 `createZipArchive`，彻底移除 fflate 依赖并减小引擎包体。

## Summary

PR #10481 描述：USDZ 导出器是引擎唯一使用 fflate 的位置且文件不压缩存储，导致每个 bundle 都携带永不运行的压缩器。引擎原有私有于 SOG 加载器的 ZIP 读取器，作者将其与新写的 `createZipArchive` 一并迁入 `src/core/zip-archive.js`（不对外导出）：`parseZipArchive` 从 `sog-bundle.js` 原样搬移，`createZipArchive` 接收 `{filename, data}` 文件列表与数据对齐参数。`UsdzExporter` 改用后者取代 `alignFiles`；构建脚本不再处理 fflate，示例不再提供 fflate，根 `package.json` 移除 fflate（示例应用保留自身依赖）。体积 minified 2,893→2,885 KB、gzipped 735.6→731.2 KB；同输入导出的 USDZ 与 main 字节级一致，并新增 ZIP 读写测试。

## Project Applicability

- **4dgs-spatial-platform**: 若平台参考 PlayCanvas 的 SOG 加载器解析内嵌 ZIP，可复用该 `parseZipArchive`/`createZipArchive` 拆分思路，去掉额外压缩库依赖；同时可作为 .sog 资产封包导出的实现参考。

## Verification & Evidence

- **Read Depth**: `deep`
- PR 描述 (#10481): USDZ 导出器是引擎唯一使用 fflate 之处且文件不压缩；引擎原有 SOG 私有 ZIP 读取器迁入 `src/core/zip-archive.js`，新增 `createZipArchive`。
- PR diff: `src/core/zip-archive.js` +237/-0；`src/extras/exporters/usdz-exporter.js` +7/-32 改用 `createZipArchive`；`src/framework/parsers/sog-bundle.js` +1/-83 移出 `parseZipArchive`；根 `package.json` 移除 fflate 0.8.3。
- PR 描述: minified 2,893→2,885 KB、gzipped 735.6→731.2 KB；同输入导出 USDZ 与 main 字节一致，新增 `test/core/zip-archive.test.mjs`（+85 行）覆盖对齐与读写。
