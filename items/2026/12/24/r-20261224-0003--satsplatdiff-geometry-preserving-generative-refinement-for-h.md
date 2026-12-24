---
schema_version: 1
id: "r-20261224-0003"
title: "SatSplatDiff: Geometry-preserving generative refinement for high-fidelity satellite Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "metadata"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization", "relighting-appearance"]
url: "https://arxiv.org/abs/2606.27223"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2606.27223"
arxiv_version: 1
aliases: ["arxiv:2606.27223"]
related_ids: []
sources: ["arxiv_rss@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SatSplatDiff: Geometry-preserving generative refinement for high-fidelity satellite Gaussian Splatting

- **ID**: `r-20261224-0003` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2606.27223
- **Code**: `none`

## One-Liner

SatSplatDiff 在 DSM 初始化与 2DGS 阴影投射基础上加入单目深度监督、多尺度几何细化与阴影引导生成式细化，卫星 3DGS 几何 MAE 最多降 13.4%、FID-CLIP 提升 28%–45%。

## Summary

arXiv:2606.27223 摘要：卫星影像俯视视角导致建筑立面监督不足、表面空洞与保真度下降；既有生成式细化逐视角独立处理，会产生幻觉、破坏照片一致性并导致几何退化。SatSplatDiff 基于前作 SatSplat 的光摄影测量 DSM 初始化与 2DGS 阴影投射，先引入单目深度监督与多尺度几何细化得到几何准确且正则化良好的表面表示，再进行阴影引导的生成式细化：由计算的阴影图引导高斯与底层几何保持一致，在提升视觉保真度的同时减少几何退化。在 MVS3DM 与 DFC2019 上报告几何 MAE 最多降低 13.4%、FID-CLIP 提升 28%–45%，项目页 gdaosu.github.io/SatSplatDiff，未见代码链接。

## Project Applicability

- **3d-pipeline**: 卫星俯视场景与手机随意拍摄差异大，但单目深度监督、多尺度几何细化与阴影一致性约束可作为稀疏/弱视角场景抑制生成式幻觉的参考；仅摘要，需评估俯视假设的迁移性。

## Verification & Evidence

- **Read Depth**: `metadata`
- arXiv 摘要 (`2606.27223`): 卫星俯视导致立面监督不足；SatSplatDiff 引入单目深度监督与多尺度几何细化，并以阴影图引导生成式细化使高斯保持几何一致。
- arXiv 摘要: 在 MVS3DM 与 DFC2019 上几何 MAE 最多降低 13.4%、FID-CLIP 提升 28%–45%；项目页 gdaosu.github.io/SatSplatDiff，未见代码链接。
