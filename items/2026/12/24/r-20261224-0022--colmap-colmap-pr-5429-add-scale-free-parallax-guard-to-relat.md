---
schema_version: 1
id: "r-20261224-0022"
title: "colmap/colmap PR #5429: Add scale-free parallax guard to relative pose benchmark scoring"
kind: "pr"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "metadata"
relevance_score: 3.1
target_projects: ["3d-pipeline"]
tags: ["benchmarks-datasets", "calibration", "sfm-pose-free"]
url: "https://github.com/colmap/colmap/pull/5429"
code_status: "not_applicable"
code_url: null
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5429", "url:https://github.com/colmap/colmap/pull/5429"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5429: Add scale-free parallax guard to relative pose benchmark scoring

- **ID**: `r-20261224-0022` | **Kind**: `pr` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://github.com/colmap/colmap/pull/5429

## One-Liner

COLMAP PR #5429 为相对位姿基准评分加入无尺度视差护栏（默认 0.5°）：GT 基线过小的图像对只评旋转不评平移，并引入逐图 GT 深度发现与 dir% 透明上报。

## Summary

PR #5429 描述：改进 `benchmark/reconstruction` 的相对位姿评测，新增无尺度成对 GT 视差护栏 `--min_parallax_deg`（默认 0.5°，范围 [0,90)）：GT 相机中心基线低于 `max(position_accuracy_gt, min(d_i,d_j)*tan(min_parallax_deg))` 的图像对仅按旋转评分（估计平移有限时 dt=0，否则 180°），因亚 0.5° 视差下平移方向对位置误差呈病态；设 0 可复现旧行为。新增 `SceneInfo.image_depths` 逐图 GT 深度（以 `scene_depth` 兜底）：`compute_image_depths` 取稀疏 GT 中每图中位正深度，缺失时回退到 GT 连通分量中位数，再回退整场景值；`tartanair-v2` 通过深度 PNG 并行计算；无 3D 点或无深度的数据集回退 `position_accuracy_gt`。每场景单次解析深度并复用于误差与评分覆盖率统计，新增 `dir%` 列透明报告。

## Project Applicability

- **3d-pipeline**: 若管线自带标定/位姿评测（含手机多视角与小基线图像对），该视差护栏与逐图深度归一化思路可避免小基线对被平移误差主导；注意它是评测口径改动，比较历史分数需统一 `--min_parallax_deg 0` 或重算基线。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#5429): 新增 `--min_parallax_deg`（默认 0.5，范围 [0,90)）无尺度视差护栏；GT 基线低于 `max(position_accuracy_gt, min(d_i,d_j)*tan(min_parallax_deg))` 的成对图像只评旋转（dt=0 或 180°），设 0 复现旧行为。
- PR 描述: 新增 `SceneInfo.image_depths` 逐图 GT 深度与 `compute_image_depths`（缺失回退连通分量中位数再回退 `scene_depth`），`tartanair-v2` 用深度 PNG 并行计算；单次解析供误差与 `dir%` 覆盖率统计复用。
