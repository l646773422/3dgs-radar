---
schema_version: 1
id: "r-20270102-0004"
title: "colmap/colmap PR #5492: cuNLS: Support all robust loss functions and local/global mapper BA"
kind: "pr"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.2
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "reconstruction"]
url: "https://github.com/colmap/colmap/pull/5492"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5492"
license: "BSD-3-Clause"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5492", "url:https://github.com/colmap/colmap/pull/5492"]
related_ids: []
sources: ["github_repo:colmap/colmap@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5492: cuNLS: Support all robust loss functions and local/global mapper BA

- **ID**: `r-20270102-0004` | **Kind**: `pr` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://github.com/colmap/colmap/pull/5492
- **Code**: https://github.com/colmap/colmap/pull/5492 (`released`, license: `BSD-3-Clause`)

## One-Liner

COLMAP 已合并 PR #5492 为 cuNLS 实现全部鲁棒损失并接入增量/全局 BA 与 pycolmap：A100 上 ETH3D 端到端 158.84 s vs Ceres 1057.93 s（6.66×），IMC2023 1105 图 591.50 s vs 3668.09 s（6.20×），精度与 Ceres 持平且远优于 Caspar。

## Summary

COLMAP 已合并 PR #5492（cuNLS 栈第 5 部分）：为 cuNLS GPU 后端实现 TRIVIAL/SOFT_L1/CAUCHY/HUBER/GEMAN_MCCLURE 全部损失与权重缩放，评估时用双精度核对与 Ceres 相同损失并修正初始观测位于相机背后的计数逻辑；将 BundleAdjustmentBackend::CUNLS 接入 IncrementalPipeline（局部 SOFT_L1、全局 TRIVIAL）、IncrementalMapper、GlobalMapper（默认 HUBER、精化 TRIVIAL）、AutomaticReconstructionController、CLI 参数与 pycolmap。基准（22 核 Xeon + A100 80GB，同预提取 SIFT 数据库）：ETH3D DSLR 13 场景 454 图端到端 cuNLS 158.84 s vs Ceres 1057.93 s（6.66×）vs Caspar 739.07 s（1.43×），相对 AUC@1°/5° 20.35/54.60 略优于 Ceres 19.63/53.65 且 418/454 对齐（Caspar 369）；IMC2023 4 场景 1105 图 cuNLS 591.50 s vs Ceres 3668.09 s（6.20×）与 Caspar 1245.50 s（2.95×），精度与 Ceres 持平（AUC@1° 54.79 vs Caspar 41.25）；独立全局 BA 13 场景 4.74 s vs Ceres 30.78 s（6.49×）vs Caspar 15.00 s（3.16×），FP64 终值 RMS 与 Ceres 匹配 12/13。

## Project Applicability

- **3d-pipeline**: 大规模 SfM/BA 可直接启用 cuNLS 后端获得数倍 GPU 加速且保持 Ceres 精度，显著优于有精度回退的 Caspar；需 COLMAP 编译开启 CUNLS 与 CUDA，适合批量重建与长轨迹 BA 提速。

## Verification & Evidence

- **Read Depth**: `deep`
- 水合 PR 摘要/diff：cuNLS 实现 TRIVIAL/SOFT_L1/CAUCHY/HUBER/GEMAN_MCCLURE 损失与 weight 缩放，接入 IncrementalPipeline、GlobalMapper、AutomaticReconstructionController、CLI 与 pycolmap
- PR #5492 基准（A100 80GB）：ETH3D 13 场景 454 图端到端 cuNLS 158.84 s vs Ceres 1057.93 s（6.66×），Rel AUC@1°/5° 20.35/54.60 vs Ceres 19.63/53.65；Caspar 739.07 s 且仅 369/454 对齐
- PR #5492 基准：IMC2023 4 场景 1105 图 cuNLS 591.50 s vs Ceres 3668.09 s（6.20×），Rel AUC@1° 54.79 持平；Caspar 1245.50 s 且 AUC@1° 降至 41.25
- PR #5492 基准：独立全局 BA 13 场景 4.74 s vs Ceres 30.78 s（6.49×）/Caspar 15.00 s（3.16×），FP64 终值 RMS 与 Ceres 匹配 12/13
- PR 状态查询：colmap/colmap #5492 已 MERGED；5/5 CTest 套件在 Linux x86_64 + A100 通过
