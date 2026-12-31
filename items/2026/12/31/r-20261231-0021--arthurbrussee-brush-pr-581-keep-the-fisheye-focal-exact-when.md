---
schema_version: 1
id: "r-20261231-0021"
title: "ArthurBrussee/brush PR #581: Keep the fisheye focal exact when the KB4 polynomial folds inside the image"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/581"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/581"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:581", "url:https://github.com/ArthurBrussee/brush/pull/581"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #581: Keep the fisheye focal exact when the KB4 polynomial folds inside the image

- **ID**: `r-20261231-0021` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/581
- **Code**: https://github.com/ArthurBrussee/brush/pull/581 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #581 修复 KB4 畸变多项式折点落在图像内时鱼眼焦距往返 fov_to_focal→fov_to_focal 失真问题：cull 处继续钳制折点，但相机焦距计算不再被截断，保持焦距精确。

## Summary

Brush PR #581（Fixes #564）：Camera 以视场角存内参并每次渲染经 fov_to_focal 回转焦距；自 #538 起 kb4_invert_d 把越过畸变多项式折点的目标钳制到折点，对 cull 正确，但图像边缘越过折点时使 focal_to_fov→fov_to_focal 有损，回转焦距变长。PR 保留 cull 钳制同时修复焦距计算。属训练/相机模型修复，仅摘要口径（PR 正文），未深读 diff。

## Project Applicability

- **3d-pipeline**: 若管线使用 Brush/鱼眼 KB4 相机模型，涉及广角手机镜头的焦距精度保障；可作坐标与相机模型校验参考。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：kb4_invert_d 对越过折点的目标钳制导致 focal_to_fov→fov_to_focal 有损、焦距变长；本 PR 保持焦距精确
