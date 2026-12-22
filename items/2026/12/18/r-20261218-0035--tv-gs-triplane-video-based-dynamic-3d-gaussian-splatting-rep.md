---
schema_version: 1
id: "r-20261218-0035"
title: "TV-GS: Triplane Video-based Dynamic 3D Gaussian Splatting Representation for 2D Video Coding"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.5
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "compression-formats"]
url: "https://arxiv.org/abs/2612.23454"
code_status: "placeholder"
code_url: "https://github.com/Vincentqyw/cv-arxiv-daily"
license: null
venue: "2026 International Conference on Computing, Networking and Communications (ICNC), pp. 1-6, 2026"
arxiv_id: "2612.23454"
arxiv_version: 1
aliases: ["arxiv:2612.23454", "doi:10.1109/icnc68183.2026.11416836"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# TV-GS: Triplane Video-based Dynamic 3D Gaussian Splatting Representation for 2D Video Coding

- **ID**: `r-20261218-0035` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.23454
- **Code**: https://github.com/Vincentqyw/cv-arxiv-daily (`placeholder`, license: `unknown`)
- **Venue**: 2026 International Conference on Computing, Networking and Communications (ICNC), pp. 1-6, 2026

## One-Liner

IEEE ICNC 2026 论文，提出面向标准 2D 视频编码的锚点三平面视频动态 3DGS 框架 TV-GS。

## Summary

TV-GS 利用锚点位置、三平面特征与轻量 MLP 表示相对锚点的神经高斯属性，并将动态场景属性组织为 2D 三平面视频流，直接复用现有 2D 视频编解码器挖掘时空冗余，提供面向工程部署的体积视频流式压缩路径。

## Project Applicability

- **4dgs-spatial-platform**: 将动态 4DGS 映射到标准 2D 视频轨可复用浏览器 WebCodecs/MSE 硬件解码能力。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：锚点+三平面视频+轻量 MLP 架构，直接兼容标准 2D 视频编解码压缩动态 3DGS。

## Updates

- **2026-12-22 [venue_accepted]**: venue_accepted：arXiv journal_ref 更新为 2026 International Conference on Computing, Networking and Communications (ICNC), pp. 1-6, 2026。 ([link](https://arxiv.org/abs/2612.23454))
