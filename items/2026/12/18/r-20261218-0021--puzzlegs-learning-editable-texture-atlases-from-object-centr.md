---
schema_version: 1
id: "r-20261218-0021"
title: "PuzzleGS: Learning Editable Texture Atlases from Object-Centric 3D Gaussian Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.3
target_projects: ["4dgs-spatial-platform"]
tags: ["segmentation-editing", "relighting-appearance"]
url: "https://arxiv.org/abs/2612.26152"
code_status: "none"
code_url: null
license: null
venue: "AAAI 2027"
arxiv_id: "2612.26152"
arxiv_version: 1
aliases: ["arxiv:2612.26152"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# PuzzleGS: Learning Editable Texture Atlases from Object-Centric 3D Gaussian Splatting

- **ID**: `r-20261218-0021` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.26152
- **Code**: `none`
- **Venue**: AAAI 2027

## One-Liner

AAAI 2027 主会论文，将预训练 3DGS 的表面高斯组织为共享规范纹理图集，支持免重训的交互式贴图替换与绘制。

## Summary

PuzzleGS 在冻结几何的前提下，学习表面对齐高斯与共享纹理图集之间的抗畸变双向映射，并在定制光栅化器中通过雅可比近似完成逐像素图集采样。外观被分解为共享反照率、逐面片着色、视角残差球谐及残差面片层，使纹理编辑与重绘无需重训且显著降低畸变。

## Project Applicability

- **4dgs-spatial-platform**: 对舞台展示与交互编辑场景中 3DGS 资产的运行时换肤、涂鸦与外观定制具有启发。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：通过抗畸变双向映射与外观分解将 3DGS 映射到规范纹理图集，支持免重训纹理编辑。
