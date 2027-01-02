---
schema_version: 1
id: "r-20270102-0008"
title: "colmap/colmap PR #5486: cuNLS: Support <=6-param camera models, constant rigs, and BA interface tests"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5486"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5486"
license: "BSD-3-Clause"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5486", "url:https://github.com/colmap/colmap/pull/5486"]
related_ids: []
sources: ["github_repo:colmap/colmap@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5486: cuNLS: Support <=6-param camera models, constant rigs, and BA interface tests

- **ID**: `r-20270102-0008` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5486
- **Code**: https://github.com/colmap/colmap/pull/5486 (`released`, license: `BSD-3-Clause`)

## One-Liner

COLMAP 已合并 PR #5486 泛化 cuNLS 求解器与主机适配层，支持首批 13 种 ≤6 参数相机模型、常值 rig、额外参数先验与 BA 统一后端测试接口。

## Summary

COLMAP PR #5486（cuNLS 栈第 1 部分）：按相机模型对观测分桶，评估通用额外参数先验，支持常值 sensor_from_rig 多相机 rig、部分图像配置与外部轨迹观测；为 13 种 ≤6 参数模型实现 CUDA 投影与解析雅可比并引入 BundleAdjustmentBackend::CUNLS 到标准 BundleAdjusterBackendTest 套件。Linux x86_64 + A100 上 15 组跨后端参数化测试及 cuNLS 测试通过。已合并入上游。

## Project Applicability

- **3d-pipeline**: cuNLS 栈的基础能力，随上游版本获得；单独看无需行动。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 摘要：观测按相机模型分桶、支持常值 rig 与额外参数先验，13 种 ≤6 参数模型实现 CUDA 投影/雅可比并纳入跨后端测试
- PR 状态查询：colmap/colmap #5486 已 MERGED
