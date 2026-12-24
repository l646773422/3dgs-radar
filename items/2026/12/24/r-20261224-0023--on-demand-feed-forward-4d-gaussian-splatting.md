---
schema_version: 1
id: "r-20261224-0023"
title: "On-Demand Feed-Forward 4D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "abstract"
relevance_score: 4.1
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["4dgs-dynamic", "reconstruction", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.32778"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["arxiv:2612.32778"]
related_ids: []
sources: ["bot_search@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# On-Demand Feed-Forward 4D Gaussian Splatting

- **ID**: `r-20261224-0023` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.32778
- **Code**: `none`

## One-Liner

On-Demand Feed-Forward 4DGS 以视频为输入、按场景复杂度自适应发起时空查询，解码持久非线性 4D 高斯轨迹；八个标准基准平均 PSNR 30.5（此前 18.7–24.5）。

## Summary

arXiv:2612.32778v1（cs.CV，2026-12-20 提交；Ruxiao Duan、Daniel Wang、Patrick Rim、Qian Zhang、Zhengyang Shen、Eric Turner、Federico Tombari、Alex Wong、Dongxu Zhao）提出按需时空查询的前馈 4D 高斯泼溅。作者指出现有前馈 4DGS 多产生逐像素、瞬态且线性运动的高斯，未建立视频内持久非线性轨迹；持久设计中的像素对齐方法时空冗余严重，token 对齐方法又缺乏逐场景自适应性。方法直接从视频查询高斯轨迹，按场景复杂度在时空中自适应决定查询位置，从而建立持久非线性轨迹并减少冗余。摘要报告在八个标准化基准上，此前模型平均 PSNR 为 18.7–24.5，本方法提升至 30.5。仅摘要，未见项目页或代码链接。

## Project Applicability

- **3d-pipeline**: 属视频到 4DGS 的前馈重建路线，可与现有动态 3DGS/4DGS 训练链路对照；仅摘要，尚无代码、耗时与显存数据，先保持观察。
- **4dgs-spatial-platform**: 若平台需要从单段视频快速生成可交互 4DGS（而非离线逐场景优化），该前馈+自适应查询路线值得跟踪；关注其是否开源以及轨迹表示的流式/按需解码潜力。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.32778`): 现有前馈 4DGS 多为逐像素瞬态高斯与线性运动；本文从视频按需时空查询解码持久非线性高斯轨迹，并按场景复杂度自适应查询。
- arXiv 摘要: 八个标准化基准上此前模型平均 PSNR 18.7–24.5，本方法达 30.5；arXiv 页面标注 2026-12-20 提交 v1、cs.CV，未见代码链接。
