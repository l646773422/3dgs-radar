---
schema_version: 1
id: "r-20261230-0007"
title: "The Camera That Never Moved: How Wrong Focal Lengths Create False Motion in Feed-Forward 3D Models"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.1
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.46169"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.46169"
arxiv_version: 1
aliases: ["arxiv:2612.46169"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# The Camera That Never Moved: How Wrong Focal Lengths Create False Motion in Feed-Forward 3D Models

- **ID**: `r-20261230-0007` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.46169
- **Code**: `none`

## One-Liner

论文证明前馈 3D 模型（VGGT/π³X/DA3/MapAnything）在镜头变焦时把焦距误差解释为相机前移假运动，可用模型自身深度与焦距无参数预测 80–96% 平移误差，并以共享焦距均值二次前向无需真值校正位姿（AUC@5° +4.7~8.7）。

## Summary

该工作分析前馈 3D 模型在图像焦距变化（手机切换镜头或数码变焦）下的位姿误差机理：焦距被低估时，图像放大被模型解释为相机前移（t=(1-ŝ/s)Z），旋转场景下还伴随横向平移；误差可由模型自身预测的深度与焦距闭式预测，无需拟合参数。真实三脚架 1.95× 数码变焦下，该方法解释 VGGT、π³X、DA3、MapAnything 80–96% 的平方平移误差（光学变焦 55–74%）；移动相机注视单点时解释 73–90% 平方位置误差；3% 输入焦距干预实验验证因果性。误差根源上，三个模型的焦距估计是单视图与多视图线索加权，权重随图像对焦距的约束强度变化。因同一镜头图像共享焦距，取其估计均值作为输入做第二次前向，无需 GT 即可让 π³X 与 MapAnything 位姿 AUC@5° 在 602 个真实图像集提升 8.7/7.2 点、742 个留出集提升 7.2/4.7 点。论文 HTML 未提及开源代码。

## Project Applicability

- **3d-pipeline**: 直接适用于手机变焦/多镜头混合输入的无标定重建前处理：前馈位姿推理前可做焦距自洽聚合二次前向，成本低且不需真值；实验覆盖 VGGT、π³X、DA3、MapAnything，建议纳入相机标定与鲁棒性实验并验证对当前模型迁移。

## Verification & Evidence

- **Read Depth**: `deep`
- 摘要：1.95× 数码变焦下解释 VGGT/π³X/DA3/MapAnything 80–96% 平方平移误差，光学变焦 55–74%
- 正文 Eq.3/6：焦距误差导致前移/横向假运动，可由模型自身深度与焦距无参数预测；3% 输入焦距干预验证因果
- 摘要：共享焦距均值二次前向后 π³X/MapAnything 位姿 AUC@5° 在 602 真实集 +8.7/+7.2、742 留出集 +7.2/+4.7
- 正文：三个模型中焦距估计为单视图与多视图线索加权，权重取决于图像约束；页面未提供代码链接
