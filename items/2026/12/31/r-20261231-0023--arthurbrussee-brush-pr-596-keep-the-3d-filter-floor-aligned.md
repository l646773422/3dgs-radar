---
schema_version: 1
id: "r-20261231-0023"
title: "ArthurBrussee/brush PR #596: Keep the 3D-filter floor aligned when decimating for LOD"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.6
target_projects: ["3d-pipeline"]
tags: ["rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/596"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/596"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:596", "url:https://github.com/ArthurBrussee/brush/pull/596"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #596: Keep the 3D-filter floor aligned when decimating for LOD

- **ID**: `r-20261231-0023` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/596
- **Code**: https://github.com/ArthurBrussee/brush/pull/596 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #596 修复 LOD 抽稀 decimate_to_count 漏选 min_scale 过滤层导致与其余 splat 参数行数不一致、训练 panic 的缺陷，并增加回归测试。

## Summary

Brush PR #596：decimate_to_count 对每个 splat 参数选保留行时漏掉 min_scale；若 LOD 开始前 3D-filter floor 仍附着，floor 不再与 splat 匹配，训练在形状不匹配处 panic。默认训练结束时 floor 已移除，但短训练可能仍存在；PR 把 floor 与其他参数一起选择并补回归测试。属内部健壮性修复，仅 PR 摘要口径。

## Project Applicability

- **3d-pipeline**: 使用 Brush 做 LOD 抽稀导出时的稳定性修复参考，优先级低。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：decimate_to_count 漏选 min_scale 使 LOD floor 与 splat 行数不匹配导致 panic，本 PR 一并选择并加回归测试
