---
schema_version: 1
id: "r-20261218-0101"
title: "colmap/colmap PR #5235: Turn pose_prior_mapper into a deprecated alias of mapper"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5235"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5235"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5235", "url:https://github.com/colmap/colmap/pull/5235"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap PR #5235: Turn pose_prior_mapper into a deprecated alias of mapper

- **ID**: `r-20261218-0101` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5235
- **Code**: https://github.com/colmap/colmap/pull/5235 (`released`, license: `NOASSERTION`)

## One-Liner

colmap/colmap PR #5235 将 `pose_prior_mapper` 设为已废弃别名，统一由 `colmap mapper --Mapper.use_prior_position 1` 接管。

## Summary

在主 `mapper` 命令下注册位置先验全套 `--Mapper.*` 参数，旧命令 `pose_prior_mapper` 改为打印废弃告警并转发，同时不再原地修改数据库中的先验协方差。

## Project Applicability

- **3d-pipeline**: 若流水线使用带手机 GPS/ARKit/ARCore 位姿先验的 COLMAP CLI，建议同步切换至 `colmap mapper --Mapper.use_prior_position 1`。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #5235 描述：统一 `mapper` 位置先验 CLI 参数，废弃 `pose_prior_mapper` 并改为内存覆盖协方差。
