---
schema_version: 1
id: "r-20261231-0022"
title: "ArthurBrussee/brush PR #593: Project thin-prism fisheye distortion on the equidistant plane, like COLMAP"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.1
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/593"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/593"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:593", "url:https://github.com/ArthurBrussee/brush/pull/593"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #593: Project thin-prism fisheye distortion on the equidistant plane, like COLMAP

- **ID**: `r-20261231-0022` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/593
- **Code**: https://github.com/ArthurBrussee/brush/pull/593 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #593 让 THIN_PRISM_FISHEYE 按 COLMAP 约定在等距平面（θ·(x,y)/r，θ=atan2(r,z)）而非针孔平面评估切向与薄棱镜项，修正与 COLMAP 的鱼眼畸变模型一致性问题。

## Summary

Brush PR #593：THIN_PRISM_FISHEYE 此前在针孔平面 (u,v)=(x/z,y/z) 上评估切向 (p1,p2) 与薄棱镜 (sx1,sy1) 项；COLMAP 的 ThinPrismFisheyeCameraModel 先把点映射到等距平面 (u,v)=θ·(x,y)/r（θ=atan2(r,z)），八项系数均在该平面应用。PR 改为与 COLMAP 一致，利于跨工具相机内参迁移。仅 PR 摘要口径，未深读 diff。

## Project Applicability

- **3d-pipeline**: 手机鱼眼/超广角输入在 COLMAP 与 Brush 间复用标定参数时相关；与 PR #581/#595 同属鱼眼相机模型修正簇。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：THIN_PRISM_FISHEYE 切向与薄棱镜项改在 equidistant 平面评估，与 COLMAP ThinPrismFisheyeCameraModel 一致
