---
schema_version: 1
id: "r-20261225-0039"
title: "Kosmo-GFM: A Production-Ready Geometry Foundation Model"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "calibration", "reconstruction", "benchmarks-datasets"]
url: "https://arxiv.org/abs/2611.16840"
code_status: "released"
code_url: "https://github.com/KosmoResearch/Kosmo-GFM"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["arxiv:2611.16840", "github_repo_id:1446839269"]
related_ids: []
sources: ["radiancefields.com@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Kosmo-GFM: A Production-Ready Geometry Foundation Model

- **ID**: `r-20261225-0039` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2611.16840
- **Code**: https://github.com/KosmoResearch/Kosmo-GFM (`released`, license: `Apache-2.0`)

## One-Liner

Kosmo-GFM 是集成 GFM、PoseEngine 与 KosmoWorld 监督的场景重建系统：SpatialBench 深度/相对位姿最优，PoseEngine 在 34 场景 pose AUC 最高且耗时约为 GLUEMAP 的 20%，推理代码公开、权重非商用。

## Summary

arXiv:2611.16840v1（cs.CV，2026-11-12 提交；Hesai Kosmo 团队；Radiance Fields 2026-12-24 报道）提出 Kosmo-GFM 场景重建系统，由几何基础模型（GFM）、姿态优化引擎 PoseEngine 与来自 KosmoWorld 的重建监督组成。GFM 从图像/视频预测相机参数、深度、跨视角对应与动态 3D 点；PoseEngine 将这些预测与几何优化结合，为下游 3D/4D 高斯泼溅恢复场景级相机位姿与几何；KosmoWorld 由真实场景重建生成图像与几何监督以改进 GFM 几何预测。在 SpatialBench 的 Sparse/Medium 子集，GFM 取得对比方法中最低绝对相对深度误差（报道称加 KosmoWorld 数据后误差降 26.2%/19.7%）与最高相对位姿 AUC@5°（54.2→57.3/53.7→58.2）；在 5 个数据集上取得最低动态点与场景流平均端点误差。PoseEngine 在全部对比系统均完成的 34 个场景上取得最高场景平均 pose AUC（1°/3°/5°），累计运行 14.07 h（约 GLUEMAP 69.67 h 的 20%），PoseEngine Flash 混精 2.62 h（约 4%）。项目页 kosmoresearch.github.io/Kosmo-GFM；报道称推理代码公开、模型权重可非商用，KosmoWorld 数据未发布。

## Project Applicability

- **3d-pipeline**: 与 VGGT/DA3 路线同层竞争的生产级几何基础模型 + 场景级 PoseEngine（34 场景 pose AUC 最优、runtime 约 20% GLUEMAP），可作为前馈重建/SfM 标定链路的候选替代或对照；仅摘要与报道，需获取公开推理代码/权重（非商用）并实测手机随意拍摄场景、显存与吞吐。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要页 (`2611.16840v1`, 2026-11-12): Kosmo-GFM 集成 GFM、PoseEngine 与 KosmoWorld 监督；GFM 预测相机参数、深度、跨视角对应与动态 3D 点，PoseEngine 结合几何优化恢复场景级位姿/几何供 3D/4DGS 下游。
- arXiv 摘要: SpatialBench Sparse/Medium 上最低 AbsRel 与最高相对位姿 AUC@5°；PoseEngine 在 34 场景上 1/3/5° 场景平均 pose AUC 最高，累计 14.07h（约 GLUEMAP 69.67h 的 20%），Flash 混精 2.62h。
- Radiance Fields（Dec 24, 2026）: KosmoWorld 真实数据使 Sparse/Medium 深度误差降 26.2%/19.7%、相对位姿 AUC@5° 54.2→57.3 / 53.7→58.2；推理代码公开、权重非商用、KosmoWorld 未发布；项目页 kosmoresearch.github.io/Kosmo-GFM。

## Updates

- **2026-12-31 [code_released]**: code_released：KosmoResearch/Kosmo-GFM 作为 2611.16840 实质代码登记（Apache-2.0，96 代码文件，47 stars）；原条目由 3.9 观察上调至 4.0；此前报道称模型权重为非商用许可、KosmoWorld 未发布，本次未深读 README。 ([link](https://github.com/KosmoResearch/Kosmo-GFM))
