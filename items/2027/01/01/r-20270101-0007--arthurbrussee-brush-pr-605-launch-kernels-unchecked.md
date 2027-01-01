---
schema_version: 1
id: "r-20270101-0007"
title: "ArthurBrussee/brush PR #605: Launch kernels unchecked"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/ArthurBrussee/brush/pull/605"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/605"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:605", "url:https://github.com/ArthurBrussee/brush/pull/605"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #605: Launch kernels unchecked

- **ID**: `r-20270101-0007` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/605
- **Code**: https://github.com/ArthurBrussee/brush/pull/605 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #605 将已自带边界检查的 kernel 改为 unchecked 启动：bonsai 上 wgpu 每步快约 1.4 ms（21.7→20.3 ms/step），PSNR 不变，并补齐对 halo 越界与大 dispatch 多余 cube 的显式处理，同时检查 min_scale 长度。

## Summary

Brush PR #605（基于 #604）：新版 cubecl 会对每次启动检查所有索引，而 Brush kernel 已在内部做边界保护，因此改为 unchecked 启动。bonsai 场景在 wgpu 上约快 1.4 ms/step（21.7→20.3），CUDA 在噪声范围内，PSNR 一致。同时修复依赖隐式夹取的几处：损失 halo 读取越过图像底/右边缘，以及大扫描/光栅化 dispatch 多跑了越过末块或末瓦片的 cube，并检查 min_scale 长度。属训练内核性能修复，仅 PR 正文口径。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：unchecked 启动使 bonsai 在 wgpu 约快 1.4 ms/step（21.7→20.3），CUDA 在噪声内，PSNR 相同；修复 halo 越界与多余 cube 并检查 min_scale 长度
