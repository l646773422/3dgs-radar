---
schema_version: 1
id: "r-20261218-0019"
title: "RASplat: Reliability-Aware Gaussian Splatting for Generalizable Human Novel View Synthesis"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "filtering-denoising"]
url: "https://arxiv.org/abs/2612.26485"
code_status: "none"
code_url: null
license: null
venue: "AAAI 2027"
arxiv_id: "2612.26485"
arxiv_version: 1
aliases: ["arxiv:2612.26485"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# RASplat: Reliability-Aware Gaussian Splatting for Generalizable Human Novel View Synthesis

- **ID**: `r-20261218-0019` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.26485
- **Code**: `none`
- **Venue**: AAAI 2027

## One-Liner

AAAI 2027 论文，提出几何可靠性传播机制 RASplat，在泛化人体 3DGS 重建中显着抑制边缘漂浮物与重影。

## Summary

针对深度驱动前馈人体 3DGS 因边界与遮挡处深度不确定导致的 floater 与错位问题，RASplat 从多候选深度响应与跨视角一致性量化几何可靠性，并将其传入 3D 空间高斯属性预测模块，在 THuman2.0、THumanSit 与实拍数据上带来更干净的人体边界与更少漂浮伪影。

## Project Applicability

- **3d-pipeline**: 深度不确定性传播抑制边界漂浮物的思想对消费级视频重建的去噪滤波具有参考价值。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：结合多候选响应与跨视角一致性显式传递几何可靠性，降低人体边界漂浮与重影。
