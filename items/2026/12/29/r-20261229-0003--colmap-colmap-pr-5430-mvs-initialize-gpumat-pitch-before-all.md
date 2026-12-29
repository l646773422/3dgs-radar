---
schema_version: 1
id: "r-20261229-0003"
title: "colmap/colmap PR #5430: MVS: Initialize GpuMat pitch before allocation (fix)"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 2.6
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5430"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5430"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5430", "url:https://github.com/colmap/colmap/pull/5430"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-29"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2026-12-29T05:45:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5430: MVS: Initialize GpuMat pitch before allocation (fix)

- **ID**: `r-20261229-0003` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5430
- **Code**: https://github.com/colmap/colmap/pull/5430 (`released`, license: `NOASSERTION`)

## One-Liner

COLMAP PR #5430 修复 MVS GpuMat 构造函数未初始化 pitch_：在 cudaMallocPitch 前将 pitch_ 置 0，避免空尺寸分配或零尺寸视图下输出 pitch 未定义被误读。

## Summary

COLMAP PR #5430 修复 MVS 模块 GpuMat 构造函数的未初始化成员问题：构造函数在调用 cudaMallocPitch 前显式将 pitch_ 初始化为 0。PatchMatch 在过滤器禁用时也会构造空一致性掩码并把其 View() 传给 sweep，若零尺寸分配成功且不修改输出 pitch，未初始化成员会被暴露。作者在 Windows（RTX 3080 Ti，CUDA 13.3/13.4）与 Radeon RX 560 HIP 环境下验证空视图与 17×3 带行距拷贝；为小型 CUDA/HIP 正确性修复，对训练/渲染流程无直接影响。

## Project Applicability

- **3d-pipeline**: 仅影响 COLMAP MVS PatchMatch 在空掩码/零尺寸 CUDA 分配边界下的未定义行为，可随版本升级顺带吸收，不单独作为技术选型依据。

## Verification & Evidence

- **Read Depth**: `deep`
- GitHub PR #5430 描述：PatchMatch 构造空 consistency mask 且在 filter 禁用时仍把 View() 传入 sweep；零尺寸分配成功且输出 pitch 不变时会暴露未初始化成员。
- PR diff 摘要：src/colmap/mvs/gpu_mat.h（+5/-1）在 GpuMat(width, height, depth) 初始化列表中加入 pitch_(0) 后再调用 cudaMallocPitch。
- PR 描述：Windows RTX 3080 Ti（CUDA 13.3/13.4）与 Radeon RX 560 HIP 环境验证空视图与 17×3 pitch 拷贝，正负向用例均通过。
