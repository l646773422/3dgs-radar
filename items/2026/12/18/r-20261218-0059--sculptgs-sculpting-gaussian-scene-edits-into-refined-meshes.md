---
schema_version: 1
id: "r-20261218-0059"
title: "SculptGS: Sculpting Gaussian Scene Edits into Refined Meshes"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["segmentation-editing", "reconstruction"]
url: "https://arxiv.org/abs/2612.16913"
code_status: "released"
code_url: "https://github.com/fbzahwy/SculptGS"
license: null
venue: null
arxiv_id: "2612.16913"
arxiv_version: 3
aliases: ["arxiv:2612.16913"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# SculptGS: Sculpting Gaussian Scene Edits into Refined Meshes

- **ID**: `r-20261218-0059` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.16913
- **Code**: https://github.com/fbzahwy/SculptGS (`released`, license: `unknown`)

## One-Liner

提出 SculptGS（已开源），通过多视角编辑共识与 MegaSculpt 将 3DGS 场景编辑后的外观细节精准雕刻到精细网格表面。

## Summary

针对 2D 先验引导的 3DGS 编辑难以将局部外观细节转化为显式几何的问题，SculptGS 先由编辑后的高斯提取粗网格，再利用 MegaSculpt 与 Gaussian Edit Consensus (GEC) 多视角可靠性调制将细节转为顶点位移，在编辑外观与网格质量上较次优方法分别提升 9.3% 和 28.0%。

## Project Applicability

- **3d-pipeline**: 若资产生产管线需要从编辑后的 3DGS 导出精细碰撞/渲染网格，可作参考。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：已开源代码，在编辑外观与网格质量上分别提升 9.3% 和 28.0%。
