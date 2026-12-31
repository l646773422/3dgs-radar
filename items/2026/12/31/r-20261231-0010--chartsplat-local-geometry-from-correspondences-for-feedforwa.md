---
schema_version: 1
id: "r-20261231-0010"
title: "ChartSplat: Local Geometry from Correspondences for Feedforward Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "sfm-pose-free"]
url: "https://arxiv.org/abs/2612.48076"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.48076"
arxiv_version: 1
aliases: ["arxiv:2612.48076"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ChartSplat: Local Geometry from Correspondences for Feedforward Gaussian Splatting

- **ID**: `r-20261231-0010` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.48076
- **Code**: `none`

## One-Liner

ChartSplat 用稀疏跨视角对应构造局部表面 chart 监督前馈 2DGS 的高斯中心：种子定位、平面贴合与跨视角集合对齐三项约束经有界修正分支回传，推理时移除辅助模块，RE10K 较 SurfSplat +0.46 dB。

## Summary

摘要针对前馈 2D 高斯泼溅从两张带位姿图像重建时、源视角高斯中心只受目标视角渲染弱间接监督的问题：ChartSplat 把每个经核验的匹配转为局部表面 chart，并在训练中传播其几何信号到同表面邻近未匹配中心。它构造共享局部 chart 与两组独立采样的源侧中心，用三项互补约束监督中心——种子定位锚定匹配 3D 点、平面贴合约束未匹配中心在局部 chart 内、跨视角集合对齐耦合两组中心分布；几何更新经有界中心修正分支选择性路由，推理时移除 chart 构造与路由模块仍保持原前馈流水线。RE10K 上平均 PSNR 较 SurfSplat +0.46 dB 并改善所有重叠度分组，在 ACID、DTU、ScanNet 上为对比的有位姿方法中最佳 PSNR。仅摘要口径，未见代码链接。

## Project Applicability

- **3d-pipeline**: 前馈 2DGS 几何监督改进对手机稀疏双图输入有参考价值；三项 chart 约束与推理期零开销设计可借鉴，暂无代码。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：把核验匹配转为局部表面 chart，三项约束（种子定位、平面贴合、跨视角集合对齐）监督邻近高斯中心
- 候选摘要：RE10K 平均 PSNR 较 SurfSplat +0.46 dB；ACID/DTU/ScanNet 上有位姿方法最佳；推理时移除辅助模块
