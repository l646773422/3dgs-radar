---
schema_version: 1
id: "r-20270101-0008"
title: "ArthurBrussee/brush PR #604: Add an opt-in CUDA backend"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/ArthurBrussee/brush/pull/604"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/604"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:604", "url:https://github.com/ArthurBrussee/brush/pull/604"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #604: Add an opt-in CUDA backend

- **ID**: `r-20270101-0008` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/604
- **Code**: https://github.com/ArthurBrussee/brush/pull/604 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #604 新增默认关闭的 opt-in CUDA 训练后端（cubecl CUDA runtime），查看器仍用 wgpu；目前仅跑通不快（bonsai 2000 步约 23 ms/step，wgpu 为 20–23），并改用 LinearView 适配 CUDA 行填充与未清零缓冲。

## Summary

Brush PR #604：为 brush-app/brush-cli 增加默认关闭的 cuda feature，在 cubecl CUDA runtime 上训练，查看器保持 wgpu，可用 BRUSH_BACKEND=wgpu 切回。目前仅功能可用、尚无速度收益：bonsai 2000 步 CUDA 约 23 ms/step，wgpu 约 20–23，PSNR 相同。CUDA 会填充 tensor 行，kernel 改通过 cubecl LinearView 读取 burn tensor 取代 into_contiguous，生成的 wgpu shader 基本不变；新增转置输入测试；修复 CUDA 不零初始化新缓冲导致无可见 splat 渲染读取未初始化索引的问题；exclusive-memory-only 仅在 macOS 设置。CI 只编译 CUDA 路径，NVIDIA 卡上需本地跑 cargo test --features brush-cube/cuda。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：新增默认关闭 cuda feature，查看器保持 wgpu，BRUSH_BACKEND=wgpu 可切回；bonsai 2000 步 CUDA 约 23 ms/step 与 wgpu 20–23 相当，PSNR 相同
