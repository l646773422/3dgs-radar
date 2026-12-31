---
schema_version: 1
id: "r-20261218-0043"
title: "GeoPilot: Pretrained Geometry Transformers as Endpoint Predictors for Iterative 3D Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.5
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "calibration"]
url: "https://arxiv.org/abs/2612.22227"
code_status: "none"
code_url: "https://github.com/Vincentqyw/cv-arxiv-daily"
license: null
venue: null
arxiv_id: "2612.22227"
arxiv_version: 2
aliases: ["arxiv:2612.22227"]
related_ids: []
sources: ["arxiv_api@2026-12-18", "arxiv_rss@2026-12-31"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# GeoPilot: Pretrained Geometry Transformers as Endpoint Predictors for Iterative 3D Reconstruction

- **ID**: `r-20261218-0043` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.22227
- **Code**: https://github.com/Vincentqyw/cv-arxiv-daily (`none`, license: `unknown`)

## One-Liner

GeoPilot 将冻结的 VGGT/Pi3 几何 Transformer 改造为免训练的迭代相机位姿终点预测器，探索跨视角位置编码几何反馈机制。

## Summary

GeoPilot 在每次迭代中利用当前估计位姿将局部点图变换到公共坐标系，并将 3D 坐标编码为跨视角注意力的附加旋转位置编码，从而引导冻结几何 Transformer 迭代精修相机位姿。论文在 Pi3 与 VGGT 上系统分析了反馈注入位置与多种确定/随机采样轨迹对位姿收敛的影响。

## Project Applicability

- **3d-pipeline**: 与 EPO 互补的“纯前馈几何大模型免重训迭代位姿精修”路线，值得跟踪其与传统 BA 的精度/耗时对比。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：将公共坐标系 3D 点编码为交叉注意力旋转位置编码反馈给冻结 Pi3/VGGT，实现免训练迭代位姿精修。

## Updates

- **2026-12-27 [arxiv_revision]**: arXiv v2（2026-12-23）重传，摘要与 v1 一致、文件大小未变，未见方法/实验实质变更；维持 watchlist 3.5。 ([link](https://arxiv.org/abs/2612.22227v2))
