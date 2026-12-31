---
schema_version: 1
id: "r-20261231-0029"
title: "colmap/colmap PR #5469: Preserve border pixels in bilinear image warps"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5469"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5469"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5469", "url:https://github.com/colmap/colmap/pull/5469"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5469: Preserve border pixels in bilinear image warps

- **ID**: `r-20261231-0029` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5469
- **Code**: https://github.com/colmap/colmap/pull/5469 (`released`, license: `NOASSERTION`)

## One-Liner

COLMAP PR #5469 修复双线性图像 warp 在右/下边缘留下 1 像素黑边的边界处理：image_undistorter 在图像已满足 --max_image_size 且针孔内参不变时不再裁出黑边。

## Summary

COLMAP PR #5469：--max_image_size 2000 等场景下图像已满足尺寸限制且针孔相机内参不变，双线性插值仍会在右边和底边留 1 像素黑边；PR 修复边界像素保持问题。属图像去畸变/缩放质量修复，仅 PR 摘要口径。

## Project Applicability

- **3d-pipeline**: 手机图像去畸变预处理链路的细节修复，可避免边缘黑边影响特征匹配与边界高斯；升级 COLMAP 时受益。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：image_undistorter 在尺寸已满足 --max_image_size 时双线性 warp 在右/下边留 1 像素黑边，本 PR 修复边界处理
