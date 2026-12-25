---
schema_version: 1
id: "r-20261225-0031"
title: "playcanvas/engine PR #10482: perf: Pack the area light lookup tables"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.9
target_projects: ["4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "rendering-optimization", "compression-formats"]
url: "https://github.com/playcanvas/engine/pull/10482"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10482", "url:https://github.com/playcanvas/engine/pull/10482"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10482: perf: Pack the area light lookup tables

- **ID**: `r-20261225-0031` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10482

## One-Liner

PlayCanvas PR #10482 把面积光两张 base64 半浮点 LUT（87 KB，gzip 56 KB）改为存储相邻差值的紧凑编码，无精度损失；playcanvas.min.js gzip 802.3→763.6 KB、带面积光小应用 304.7→266.5 KB，解码 7→3 ms。

## Summary

PR #10482 描述：面积光特性自 #10141 起以 base64 半浮点保存两张查找表，占 87 KB、gzip 后仍 56 KB（半浮点与 base64 都不易压缩）。由于表随位置平滑变化，新版改存每个值与邻居的差值小整数，纹理数据与之前完全一致（含校验和测试）。体积：`playcanvas.min.js` gzip 802.3→763.6 KB、Brotli 644.6→610.6 KB、minified 2,983→2,934 KB；带面积光的 npm 小应用 gzip 304.7→266.5 KB；不带面积光的包不受影响。`decodeLutData` 仍同步解码（首帧面积光正确），Chrome 二核云机首次解码约 3 ms（原 7 ms）。作者未采用类似 SMAA 的 deflate 方案（会剩 51.4 KB gzip 且需异步解压）。

## Project Applicability

- **4dgs-spatial-platform**: 若平台打包 PlayCanvas 并使用面积光或关注首屏包体，升级可直接省约 38 KB gzip；同步解码 3 ms 不引入首帧延迟，且像素结果不变。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10482): 面积光两张 base64 半浮点 LUT 占 87 KB（gzip 56 KB），改为存储与邻居差值的小整数编码，纹理数据与之前完全一致（含校验和测试）；`decodeLutData` 仍同步，首次解码约 7→3 ms。
- PR 描述体积: `playcanvas.min.js` gzip 802.3→763.6 KB、Brotli 644.6→610.6 KB、minified 2,983→2,934 KB；带面积光的 npm 应用 gzip 304.7→266.5 KB；不带面积光的包不受影响。
