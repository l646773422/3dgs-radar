---
schema_version: 1
id: "r-20270101-0010"
title: "ArthurBrussee/brush PR #602: Test camera projections against COLMAP"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.6
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/602"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/602"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:602", "url:https://github.com/ArthurBrussee/brush/pull/602"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #602: Test camera projections against COLMAP

- **ID**: `r-20270101-0010` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/602
- **Code**: https://github.com/ArthurBrussee/brush/pull/602 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #602 新增对照 pycolmap 的相机投影测试，覆盖除 FOV 外全部 COLMAP 相机模型并要求误差 0.02 px 内；当前三个畸变峰值落在图内的透视镜头偏差 120–390 px，已列为已知损坏跳过，由 #597 修复。

## Summary

Brush PR #602（仅测试）：对每个加载的 COLMAP 相机模型（FOV 除外）将点投影结果与 pycolmap 对比，经数据集加载器与投影 kernel，要求误差在 0.02 px 内。目前三个畸变峰值位于图像内部的透视镜头偏差达 120–390 px，暂列为 known broken 跳过，#597 修复后移除该列表。COLMAP 只投影前半球，因此鱼眼超过 90° 未覆盖。为导入校正提供回归基线，仅 PR 正文口径。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：逐相机模型对照 pycolmap 投影并要求 0.02 px 内；三个图内畸变峰值的透视镜头偏差 120–390 px 列为已知损坏，#597 修复
