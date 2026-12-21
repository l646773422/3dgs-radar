---
schema_version: 1
id: "r-20261221-0018"
title: "VGGT-$\\mu$: Lightweight Relative Pose Regression at Scale"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.5
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "calibration", "reconstruction", "ecosystem-tooling"]
url: "https://arxiv.org/abs/2611.36151"
code_status: "released"
code_url: "https://github.com/davnords/vggt-mu"
license: "MIT"
venue: null
arxiv_id: "2611.36151"
arxiv_version: 1
aliases: ["arxiv:2611.36151"]
related_ids: ["r-20261218-0056", "r-20261218-0037", "r-20261218-0057"]
sources: ["arxiv_rss@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-21T05:39:06Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# VGGT-$\mu$: Lightweight Relative Pose Regression at Scale

- **ID**: `r-20261221-0018` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2611.36151
- **Code**: https://github.com/davnords/vggt-mu (`released`, license: `MIT`)

## One-Liner

VGGT-μ 以 120M 参数循环相对位姿回归替代前馈重建，500 图 1.4 秒 / 5.3 GiB、1,500 帧 4 秒 / 9 GiB，位姿精度媲美 VGGT-Ω，已以 MIT 开源并提供 PyPI 包与 COLMAP 稀疏重建。

## Summary

VGGT-μ 针对 VGGT 等前馈重建模型运行时间与显存随输入图像数快速增长的问题，改为轻量循环相对位姿回归：以 120M 参数模型预测每对图像的相对度量位姿、焦距、置信度及 6×6 信息矩阵（Cholesky 参数化保证正定），再经各向异性位姿平均合成绝对位姿；可处理不连通视图图，并可输入已知位姿/焦距作为条件。百图级单次前向，500 图 1.4 秒占 5.3 GiB，1,500 帧 4 秒占 9 GiB，而 VGGT-Ω 显存不足、π³ 需 18 分钟与 79 GiB；1,000 帧以上默认启用 ASAP-3R 稀疏全局注意力（1,000 帧 2×、2,291 帧 2.5× 加速）。仓库以 MIT 许可开源，提供 pip 包 `vggtmu`、含回环检测的 `Odometry` 视频里程计，以及 `reconstruct` 稀疏重建模块（LoMa 匹配 + 三角化 + 束调整，输出 COLMAP 模型；ETH3D 端到端约 5 秒，对比 Keystone 精修 61 秒）。

## Project Applicability

- **3d-pipeline**: 直接契合无位姿/移动端重建与标定需求：120M 模型、单卡可处理数百至上千帧、MIT 开源并提供 PyPI、COLMAP 导出与视频里程计模块，可作为 VGGT/COLMAP 初始化与长视频位姿求解的候选组件；需实测手机视频上的精度与显存。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML (`2611.36151v1`): 120M 参数循环模型预测成对相对度量位姿、焦距与 6×6 信息矩阵，以各向异性位姿平均合成绝对位姿，可处理不连通视图图；1,000 帧以上默认启用稀疏全局注意力（ASAP-3R）。
- README (`davnords/vggt-mu`): 单次前向处理 500 图耗时 1.4 s、占 5.3 GiB 显存；1,000 图约 2 s，1,500 帧 4 s / 9 GiB，而 VGGT-Ω 显存不足、π³ 需 18 分钟与 79 GiB。
- README: 提供 `vggtmu` PyPI 包、带回环检测的 `Odometry` 视频里程计，以及 `reconstruct` 模块（LoMa 匹配 + 三角化 + 束调整，输出 COLMAP 稀疏模型），ETH3D 端到端约 5 s。
- GitHub 元数据与 README: 仓库 86 stars、MIT 许可，论文与代码/权重均已公开（https://github.com/davnords/vggt-mu）。
