---
schema_version: 1
id: "r-20261221-0016"
title: "ReVar3R: Gauge-Aware Perturbation Uncertainty for Feed-Forward 3D Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "calibration", "filtering-denoising"]
url: "https://arxiv.org/abs/2610.07883"
code_status: "none"
code_url: "https://github.com/Kishore-suthersingh/3dgs-digital-twin"
license: null
venue: null
arxiv_id: "2610.07883"
arxiv_version: 3
aliases: ["arxiv:2610.07883", "github_repo_id:1455582276"]
related_ids: ["r-20261218-0056", "r-20261218-0057"]
sources: ["arxiv_rss@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ReVar3R: Gauge-Aware Perturbation Uncertainty for Feed-Forward 3D Reconstruction

- **ID**: `r-20261221-0016` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2610.07883
- **Code**: https://github.com/Kishore-suthersingh/3dgs-digital-twin (`none`, license: `unknown`)

## One-Liner

ReVar3R 指出冻结 3D 模型输出的未观测规范对称性会污染扰动不确定性，先配准到公共相似变换系再算逐点方差，免重训即可在 VGGT/π³/MASt3R 上多数条件降低 AUSE。

## Summary

ReVar3R 研究前馈 3D 重建的免训练扰动不确定性：当冻结模型输出含未观测对称性（如输出坐标系轻微旋转）时，同一远处点的多次运行方差会反映对称性而非误差，且点图闭式方差项随场景范围增长可能淹没误差信号。该方法把预测配准到公共相似变换框架后再计算逐点方差（ReVar3R-EQ 以等权秩融合对齐后的光度与视角顺序离散度及内置置信度，无需标注数据拟合权重），可对冻结模型直接使用。作者在 VGGT、π³、MASt3R 三个骨干、六个数据集、70 个评测单元上报告：18 个条件中 15 个明显降低 AUSE、1 个升高；与训练型 evidential head 相比在 DTU/KITTI 占优且跨骨干迁移无需适配，但在 TUM 与幅度校准上逊于该头。逐视角点过滤排序略有改善，但未改善合并后的多视角点云或检测稳定系统偏差。

## Project Applicability

- **3d-pipeline**: 可参考其免训练不确定性估计用于 VGGT/MASt3R 前馈重建点图的逐视角过滤与置信度排序；对合并点云与系统性偏差暂无改善，适合作为标定/质量控制模块的候选参考。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要: 揭示冻结 3D 模型输出坐标系未观测旋转导致扰动方差混入对称性，并提出配准到公共相似变换框架的 ReVar3R；在 VGGT/π³/MASt3R 上 18 个条件中 15 个降低 AUSE。

## Updates

- **2026-12-25 [code_released]**: 检测到的仓库 Kishore-suthersingh/3dgs-digital-twin 是个人 3DGS 数字孪生流水线/研究提案项目，仅在文献对照与引用中提及 ReVar3R，并非其官方实现；不视为代码发布，原条目保持 watchlist。 ([link](https://github.com/Kishore-suthersingh/3dgs-digital-twin))
- **2026-12-25 [arxiv_revision]**: 检测到 arXiv v3（2610.07883v3）；本次未深读核验修订内容，原条目保持 watchlist。 ([link](https://arxiv.org/abs/2610.07883v3))
