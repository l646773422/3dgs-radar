---
schema_version: 1
id: "r-20261225-0033"
title: "sparkjsdev/spark PR #538: Fix inverted `ownsTimer` value in SparkRenderer"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.6
target_projects: ["4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/sparkjsdev/spark/pull/538"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:538", "url:https://github.com/sparkjsdev/spark/pull/538"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# sparkjsdev/spark PR #538: Fix inverted `ownsTimer` value in SparkRenderer

- **ID**: `r-20261225-0033` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/538

## One-Liner

Spark PR #538 修正 `SparkRenderer` 中取反的 `ownsTimer` 值：应用自带 timer 时为 false、SparkRenderer 自建 timer 时为 true，使使用内置时间参数的 splat 生成器（如 particle-simulation 示例）恢复正确。

## Summary

PR #538（替换 #472）描述：修正 `ownsTimer` 值当前取反的问题。当应用提供自己的 timer 时值现为 `false`，`SparkRenderer` 自己创建 timer 时为 `true`。这确保任何使用内置时间参数（time-based parameters）的 splat 生成器重新拿到正确值，可在 `particle-simulation` 示例中观察。

## Project Applicability

- **4dgs-spatial-platform**: 若平台用 Spark 的 splat 生成器/动画并使用内置时间参数或自定义 timer，升级含该修复的版本可避免 ownsTimer 取反导致的时间行为异常；改动仅一行逻辑，风险低。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#538, 替换 #472): 修正 `ownsTimer` 取反问题——应用自带 timer 时为 `false`、`SparkRenderer` 自建 timer 时为 `true`；确保使用内置时间参数的 splat 生成器拿到正确值（可见于 particle-simulation 示例）。
