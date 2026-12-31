---
schema_version: 1
id: "r-20261231-0024"
title: "ArthurBrussee/brush PR #595: Load COLMAP SIMPLE_FISHEYE and FISHEYE cameras"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/595"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/595"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:595", "url:https://github.com/ArthurBrussee/brush/pull/595"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #595: Load COLMAP SIMPLE_FISHEYE and FISHEYE cameras

- **ID**: `r-20261231-0024` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/595
- **Code**: https://github.com/ArthurBrussee/brush/pull/595 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #595 支持加载 COLMAP 新增的 SIMPLE_FISHEYE（id 14）与 FISHEYE（id 15）相机模型，均映射为系数全零的 KannalaBrandt4 等距鱼眼；其余 COLMAP 3.11 后模型仍无法加载。

## Summary

Brush PR #595（Part of #588）：新增对 COLMAP 较新相机模型 SIMPLE_FISHEYE（id 14）与 FISHEYE（id 15）的读取，二者为无畸变等距鱼眼，按 KannalaBrandt4 零系数加载；COLMAP 3.11 后新增的其他模型仍不匹配现有 Brush 相机模型而加载失败。仅 PR 摘要口径。

## Project Applicability

- **3d-pipeline**: COLMAP 与 Brush 数据集互操作的直接改进，利于手机鱼眼/全景输入接入；依赖 Brush 时可直接受益。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：SIMPLE_FISHEYE(14) 与 FISHEYE(15) 作为零系数 KannalaBrandt4 加载；COLMAP 3.11 后其余模型仍不支持
