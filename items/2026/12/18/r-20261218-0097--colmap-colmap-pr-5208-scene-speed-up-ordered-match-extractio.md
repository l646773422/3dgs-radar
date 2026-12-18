---
schema_version: 1
id: "r-20261218-0097"
title: "colmap/colmap PR #5208: Scene: Speed up ordered match extraction from finalized graphs"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5208"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5208"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5208", "url:https://github.com/colmap/colmap/pull/5208"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap PR #5208: Scene: Speed up ordered match extraction from finalized graphs

- **ID**: `r-20261218-0097` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5208
- **Code**: https://github.com/colmap/colmap/pull/5208 (`released`, license: `NOASSERTION`)

## One-Liner

colmap/colmap PR #5208 优化已定型匹配图的有序子缓存提取，减少重复读取并将峰值内存（RSS）降低 7.9%–10.0%。

## Summary

在过滤孤立图像时避免二次读取同一图像对几何信息，直接将通过的图像对写入子图且保持输出逐字节一致，MegaScenes 293 图实测构建耗时降约 16%–20%、峰值 RSS 降 8%–10%。

## Project Applicability

- **3d-pipeline**: 提升大批量图像子集重建前数据库缓存加载效率。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #5208 实测：MegaScenes 293 图加载耗时 240.8→193.4ms、峰值 RSS 626.5→564.0 MiB (-10%)，输出逐字节一致。
