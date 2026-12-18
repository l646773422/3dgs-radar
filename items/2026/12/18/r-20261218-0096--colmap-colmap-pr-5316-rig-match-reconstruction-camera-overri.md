---
schema_version: 1
id: "r-20261218-0096"
title: "colmap/colmap PR #5316: Rig: Match reconstruction camera overrides by image name"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5316"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5316"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5316", "url:https://github.com/colmap/colmap/pull/5316"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap PR #5316: Rig: Match reconstruction camera overrides by image name

- **ID**: `r-20261218-0096` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5316
- **Code**: https://github.com/colmap/colmap/pull/5316 (`released`, license: `NOASSERTION`)

## One-Liner

colmap/colmap PR #5316 改为按图像名而非相机 ID 匹配阵列重建标定覆盖，并拒绝相互冲突的显式标定配置。

## Summary

解决数据库与重建相机 ID 不一致导致显式内参覆盖错位的问题，并在清空原有阵列/帧配置前提前校验冲突，保留原有 EXIF 回退标定。

## Project Applicability

- **3d-pipeline**: 多相机阵列或外部预标定内参注入 COLMAP 数据库时更安全可靠。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #5316 描述：按图像名映射显式标定覆盖并前置冲突拒绝，14 项 Windows MSVC/SQLite 单测通过。
