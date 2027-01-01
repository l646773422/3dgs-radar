---
schema_version: 1
id: "r-20270101-0013"
title: "ArthurBrussee/brush PR #600: Place random splats in front of their camera"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.3
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/600"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/600"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:600", "url:https://github.com/ArthurBrussee/brush/pull/600"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #600: Place random splats in front of their camera

- **ID**: `r-20270101-0013` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/600
- **Code**: https://github.com/ArthurBrussee/brush/pull/600 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #600 修复 #555：create_random_splats 因相机沿 +Z 看却生成负 Z 点，把所有随机初始 splat 放到相机背后；修正后无初始点云训练在合成场景 3000 步 PSNR 从 8.1 升至 25.8。

## Summary

Brush PR #600 修复 #555：create_random_splats 采样时把每个 splat 放在其来源相机背后——Brush 相机朝 +Z，而生成点 Z 为负；本 PR 改正符号。作者在 100 台环绕相机、128×128、与 NeRF Synthetic 同距离和视场的合成场景上无初始点云训练，8 个其他视角 PSNR：600 步 8.2→11.6，1800 步 8.1→18.2，3000 步 8.1→25.8（软件 GPU 运行，未测试 NeRF Synthetic 本体）。新增测试验证随机 splat 位于旋转相机视野内，修复前失败。作者声明使用 Claude 辅助编写改动、测试与实验，并已自行复核。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：create_random_splats 将随机 splat 放在来源相机背后（相机朝 +Z 但 Z 为负），修复后合成场景 3000 步 PSNR 8.1→25.8，并新增视野内测试
