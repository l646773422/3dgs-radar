---
schema_version: 1
id: "r-20261218-0045"
title: "RefSift-GS: Reference Sifting in 3D Gaussian Splatting for Novel View Synthesis Under Challenging Illumination"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["relighting-appearance", "filtering-denoising", "reconstruction"]
url: "https://arxiv.org/abs/2612.21736"
code_status: "released"
code_url: "https://github.com/Tsinghua9/RefSift-GS"
license: null
venue: "AAAI 2027"
arxiv_id: "2612.21736"
arxiv_version: 1
aliases: ["arxiv:2612.21736"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# RefSift-GS: Reference Sifting in 3D Gaussian Splatting for Novel View Synthesis Under Challenging Illumination

- **ID**: `r-20261218-0045` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.21736
- **Code**: https://github.com/Tsinghua9/RefSift-GS (`released`, license: `unknown`)
- **Venue**: AAAI 2027

## One-Liner

AAAI 2027 论文（代码与 RealRef-15 手持数据集已开源），通过图像与高斯双空间参考筛选解决恶劣光照下的 3DGS 瞬态污染与外观不一致。

## Summary

RefSift-GS 针对低光/变曝光拍摄引入正常曝光参考图时易把参考图中的遮挡物或瞬态变化烙印到 3DGS 的问题，设计了 RefGuard（分位数自适应 RGB 残差 + 冻结 DINOv2 语义一致性 + 参考级标定）与 PG-Trust（逐高斯信任度渲染场），在不修改基础渲染器的前提下对像素重建损失加权并构造停梯度替代目标，在 LOM、Mip-NeRF360-varying 及真实手持集 RealRef-15 上均显著优于稠密参考基线。

## Project Applicability

- **3d-pipeline**: 直击手机随意拍摄中的曝光变化、瞬态路人/遮挡干扰问题，且不改基础渲染器、已开源代码，工程接入成本低。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要与注释：已开源代码与 RealRef-15 真实手持数据集，无需修改基础 3DGS 渲染器即可筛除污染参考监督。
