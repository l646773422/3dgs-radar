---
schema_version: 1
id: "r-20270101-0009"
title: "ArthurBrussee/brush PR #599: Read nerfstudio lens intrinsics the way they are written"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/599"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/599"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:599", "url:https://github.com/ArthurBrussee/brush/pull/599"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #599: Read nerfstudio lens intrinsics the way they are written

- **ID**: `r-20270101-0009` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/599
- **Code**: https://github.com/ArthurBrussee/brush/pull/599 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #599 修正 nerfstudio transforms.json 镜头内参读取：显式 fl_x/fl_y 优先于 camera_angle_x/y；透视相机的 camera_angle 按针孔角解算；无 camera_model 时启用畸变系数与 is_fisheye；OPENCV 使用 k3。

## Summary

Brush PR #599 修复 nerfstudio 格式 transforms.json 加载时镜头参数错读的几种情况：同一层级显式 fl_x/fl_y 现在优先于 camera_angle_x/y；对透视相机，camera_angle_x/y 按 instant-ngp 写法作为纯针孔角读取（此前带畸变时会算出错误焦距）；在没有 camera_model 时改用畸变系数和 instant-ngp 的 is_fisheye，而非静默忽略（会改变此类文件的加载结果，nerfstudio 同样会应用这些系数）；OPENCV 模型纳入 k3。对手机/广角相机数据集导入与校准一致性有参考价值，仅 PR 正文口径。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：fl_x/fl_y 优先于 camera_angle；透视相机 camera_angle 按针孔角读取；无 camera_model 时使用畸变系数与 is_fisheye；OPENCV 使用 k3
