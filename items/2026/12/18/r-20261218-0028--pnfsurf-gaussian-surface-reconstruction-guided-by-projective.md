---
schema_version: 1
id: "r-20261218-0028"
title: "PNFSurf: Gaussian Surface Reconstruction Guided by Projective Normal Fields"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.5
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "filtering-denoising"]
url: "https://arxiv.org/abs/2612.24706"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.24706"
arxiv_version: 1
aliases: ["arxiv:2612.24706"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# PNFSurf: Gaussian Surface Reconstruction Guided by Projective Normal Fields

- **ID**: `r-20261218-0028` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.24706
- **Code**: `none`

## One-Liner

提出具强凸全局唯一解的投影法向场框架 PNFSurf，在弱纹理与遮挡场景下显著提升 PGSR/AmbiSuR 的高斯表面重建精度。

## Summary

PNFSurf 构建可见性与外观引导的邻域图以聚合兼容高斯的法向证据，并将渲染深度法向投影器纳入强凸场优化目标，交替执行法向场推理与高斯几何优化。在 DTU、ScanNet++、MuSHRoom、Tanks & Temples 与 Mip-NeRF 360 上集成至 PGSR 与 AmbiSuR 后均持续提升表面重建质量并保持高渲染保真度。

## Project Applicability

- **3d-pipeline**: 手机实拍室内常见弱纹理墙面几何塌陷问题，该强凸法向场引导策略可直接增强 2DGS/PGSR 表面平整度。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：投影法向场优化为强凸问题，集成到 PGSR 与 AmbiSuR 后在多个室内外基准提升表面重建精度。
