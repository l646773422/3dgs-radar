---
schema_version: 1
id: "r-20270101-0012"
title: "ArthurBrussee/brush PR #601: Share one shuffled view order across dataloader tasks"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.5
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/601"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/601"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:601", "url:https://github.com/ArthurBrussee/brush/pull/601"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #601: Share one shuffled view order across dataloader tasks

- **ID**: `r-20270101-0012` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/601
- **Code**: https://github.com/ArthurBrussee/brush/pull/601 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #601 让所有 dataloader 任务共享同一按 (seed, epoch) 派生的洗牌视图顺序，修正此前最多 64 个独立 epoch 近似有放回采样的问题；30k 步 bonsai PSNR 32.61→32.76、32.62→32.74，stump 26.71→26.68。

## Summary

Brush PR #601：此前每个 dataloader 任务各自洗牌完整视图列表，训练混入最多 64 个独立 epoch，近似有放回采样，导致部分视图提前重复而其他视图长期未用。现用共享原子计数器分发位置，每个任务由 (seed, epoch) 本地推导相同洗牌，保证每 epoch 每个视图出现一次后再重复，且抽样顺序不再依赖任务数。水合 diff 在 scene_loader.rs 引入 AtomicUsize 与共享 BatchCache 视图顺序逻辑（+76/−14）。PR 正文给出 30k 步 PSNR：bonsai 32.61→32.76 与 32.62→32.74（两个种子），stump 26.71→26.68（一个种子）；这些为 rebase 前互斥锁原型结果，最终版仅过单测与 1500 步 bonsai。

## Project Applicability

- **3d-pipeline**: 多 dataloader 任务训练 3DGS 时的采样正确性修复与小幅质量增益，可作为自有训练器视图采样实现与回归测试参考。

## Verification & Evidence

- **Read Depth**: `deep`
- 候选 PR 正文：此前每任务独立洗牌相当于最多 64 个独立 epoch（近似有放回），修复为共享原子计数与 (seed, epoch) 派生统一顺序，每视图先各出现一次
- 候选 PR 正文：30k PSNR bonsai 32.61→32.76 与 32.62→32.74，stump 26.71→26.68；最终版仅单测与 1500 步 bonsai，非 30k 结果
- 水合 PR diff：scene_loader.rs 引入 AtomicUsize 与共享 epoch 洗牌视图顺序（约 +76/−14）；水合仓库元数据 License Apache-2.0
