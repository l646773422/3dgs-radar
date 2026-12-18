---
schema_version: 1
id: "r-20261218-0067"
title: "playcanvas/splat-transform PR #394: Report per-filter Gaussian counts on the streaming path"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.1
target_projects: ["3d-pipeline"]
tags: ["filtering-denoising", "ecosystem-tooling"]
url: "https://github.com/playcanvas/splat-transform/pull/394"
code_status: "released"
code_url: "https://github.com/playcanvas/splat-transform/pull/394"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:905829672#pr:394", "url:https://github.com/playcanvas/splat-transform/pull/394"]
related_ids: []
sources: ["github_repo:playcanvas/splat-transform@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/splat-transform PR #394: Report per-filter Gaussian counts on the streaming path

- **ID**: `r-20261218-0067` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/splat-transform/pull/394
- **Code**: https://github.com/playcanvas/splat-transform/pull/394 (`released`, license: `MIT`)

## One-Liner

playcanvas/splat-transform PR #394 在流式路径中零额外扫描地输出每个过滤步骤（NaN/值/盒/球裁剪）剔除的高斯计数。

## Summary

此前在多级过滤器串联调参时 CLI 仅展示最终大小，无法定位哪一步删除最多高斯。PR #394 直接复用流式管线已有输入计数与选择索引，逐级打印每步移除量并兼容 `--quiet`，方便后处理流水线自动化调试与质检。

## Project Applicability

- **3d-pipeline**: 便于在自动化导出脚本中监控不透明度过滤与空间裁剪各环节的原语损耗。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #394 描述：零额外扫描输出 NaN/value/box/sphere 逐级剔除统计，39 项 CLI/process-source 测试通过。
