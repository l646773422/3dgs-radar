---
schema_version: 1
id: "r-20261231-0025"
title: "ArthurBrussee/brush PR #589: Load nerfstudio datasets with a PINHOLE camera model"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/589"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/589"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:589", "url:https://github.com/ArthurBrussee/brush/pull/589"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #589: Load nerfstudio datasets with a PINHOLE camera model

- **ID**: `r-20261231-0025` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/589
- **Code**: https://github.com/ArthurBrussee/brush/pull/589 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #589 修复 nerfstudio 数据加载器拒绝 transforms.json 中 PINHOLE camera_model 的回归（自 #444 起仅接受 OPENCV/OPENCV_FISHEYE/PERSPECTIVE）。

## Summary

Brush PR #589（Fixes #535）：自 #444 起 nerfstudio 加载器只接受 OPENCV、OPENCV_FISHEYE、PERSPECTIVE，导致带 "camera_model": "PINHOLE" 的 transforms.json 报 Unsupported nerfstudio camera_model `PINHOLE`；nerfstudio 本身会把 SIMPLE_PINHOLE、PINHOLE、SIMPLE_RADIAL、RADIAL、OPENCV 映射到 perspective 相机。PR 恢复对 PINHOLE 的加载。仅 PR 摘要口径。

## Project Applicability

- **3d-pipeline**: 用 Brush 读取 nerfstudio/COLMAP 风格数据集时的兼容性修复，便于手机多视角数据集复用。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：nerfstudio 加载器自 #444 仅接受 OPENCV/OPENCV_FISHEYE/PERSPECTIVE，PINHOLE transforms.json 报错；本 PR 恢复支持
