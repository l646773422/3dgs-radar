---
schema_version: 1
id: "r-20261218-0095"
title: "colmap/colmap PR #5286: SfM: Count registered neighbors when adding an image (fix)"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5286"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5286"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5286", "url:https://github.com/colmap/colmap/pull/5286"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap PR #5286: SfM: Count registered neighbors when adding an image (fix)

- **ID**: `r-20261218-0095` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5286
- **Code**: https://github.com/colmap/colmap/pull/5286 (`released`, license: `NOASSERTION`)

## One-Liner

colmap/colmap PR #5286 修复流式 `ObservationManager.add_image()` 邻居可见性计数遗漏，并将 8192 帧参考图插入耗时由 1870 µs 降至 206.8 µs（9x 加速）。

## Summary

改为仅遍历新图像匹配到的已有图像并按快照校验注册状态，修复匹配后插入或阵列分阶段插入时的对应点数错漏问题，同时大幅降低大规模流式 SfM 的单帧插入延迟。

## Project Applicability

- **3d-pipeline**: 使用 pycolmap 流式增量加图建图时可避免计数异常并获得近量级加速。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #5286 实测：8192 已注册参考帧下 `AddImage` 中位耗时由 1870.0 µs 降至 206.8 µs，16 项单测通过。
