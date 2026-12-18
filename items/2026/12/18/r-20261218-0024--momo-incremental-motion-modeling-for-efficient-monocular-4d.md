---
schema_version: 1
id: "r-20261218-0024"
title: "MoMo: Incremental Motion Modeling for Efficient Monocular 4D Gaussian Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["4dgs-dynamic", "reconstruction", "compression-formats"]
url: "https://arxiv.org/abs/2612.25425"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.25425"
arxiv_version: 1
aliases: ["arxiv:2612.25425"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# MoMo: Incremental Motion Modeling for Efficient Monocular 4D Gaussian Reconstruction

- **ID**: `r-20261218-0024` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.25425
- **Code**: `none`

## One-Liner

针对单目随意视频 4DGS 重建提出渐进式刚体运动基优化 MoMo，以更少运动基与参数匹配 Shape of Motion 质量并避免过拟合。

## Summary

论文分析发现 Shape of Motion (SoM) 固定数量的低秩运动基在 3–5 个基之后便开始过拟合训练视角。MoMo 从单个主运动基出发，仅在轨迹残差较高区域按需新增运动基，在 DyCheck 与 NVIDIA 数据集上分别以平均 8.1 和 6.0 个基（少于默认的 10 个）及更少运动参数追平 SoM 渲染质量，并使运动基更贴合真实运动物体。

## Project Applicability

- **3d-pipeline**: 直接面向单目随意手机视频的 4D 重建场景，降低运动模型过拟合。
- **4dgs-spatial-platform**: 更紧凑的刚体运动基表示有利于降低 Web 端 4DGS 的运动参数传输与着色器混合开销。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：渐进按残差增加刚体运动基，在 DyCheck/NVIDIA 上以平均 8.1/6.0 个基追平 SoM 质量。
