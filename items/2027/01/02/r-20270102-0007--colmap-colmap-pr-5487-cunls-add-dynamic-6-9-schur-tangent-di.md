---
schema_version: 1
id: "r-20270102-0007"
title: "colmap/colmap PR #5487: cuNLS: Add dynamic 6/9 Schur tangent dispatch and OPENCV / OPENCV_FISHEYE models"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5487"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5487"
license: "BSD-3-Clause"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5487", "url:https://github.com/colmap/colmap/pull/5487"]
related_ids: []
sources: ["github_repo:colmap/colmap@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5487: cuNLS: Add dynamic 6/9 Schur tangent dispatch and OPENCV / OPENCV_FISHEYE models

- **ID**: `r-20270102-0007` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5487
- **Code**: https://github.com/colmap/colmap/pull/5487 (`released`, license: `BSD-3-Clause`)

## One-Liner

COLMAP 已合并 PR #5487 为 cuNLS 增加 6/9 维 Schur 切空间动态分派并补齐 OPENCV 与 OPENCV_FISHEYE 的 CUDA 投影与解析雅可比。

## Summary

COLMAP PR #5487（cuNLS 栈第 2 部分）：将 cuNLS 求解器按保留块切空间维度模板化，<=6 参数相机模型走 SolveWithTangent<6> 避免位姿填充开销，仅当可变成像参数 >=6 时走 9 维；实现 OPENCV 与 OPENCV_FISHEYE 的 CUDA 投影与解析雅可比，并扩展跨后端测试覆盖混合相机模型。Linux x86_64 + A100 上三个 BA 测试套件通过。已合并入上游。

## Project Applicability

- **3d-pipeline**: cuNLS 栈的相机模型扩展与求解维度优化，随 #5492 一并生效。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 摘要：cuNLS 按 Tangent∈{6,9} 动态分派，新增 OPENCV/OPENCV_FISHEYE CUDA 投影与解析雅可比及混合相机模型测试
- PR 状态查询：colmap/colmap #5487 已 MERGED
