---
schema_version: 1
id: "r-20261225-0016"
title: "SpatialTrackerV2: 3D Point Tracking Made Easy"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["3d-pipeline"]
tags: ["4dgs-dynamic", "sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2507.12462"
code_status: "released"
code_url: "https://github.com/henry123-boy/SpaTrackerV2"
license: "NOASSERTION"
venue: null
arxiv_id: "2507.12462"
arxiv_version: 3
aliases: ["arxiv:2507.12462", "github_repo_id:997818491"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SpatialTrackerV2: 3D Point Tracking Made Easy

- **ID**: `r-20261225-0016` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2507.12462
- **Code**: https://github.com/henry123-boy/SpaTrackerV2 (`released`, license: `NOASSERTION`)

## One-Liner

SpatialTrackerV2 把点跟踪、单目深度与相机位姿统一为端到端前馈 3D 点跟踪器，将世界空间运动分解为场景几何、相机自运动与像素级物体运动，TAPVid-3D 较相机空间方法高 50%+。

## Summary

arXiv:2507.12462（cs.CV；本次 replace 公告）提出前馈单目视频 3D 点跟踪器 SpatialTrackerV2，超越基于现成模块的流水线：把点跟踪、单目深度与相机位姿估计的内在联系统一到一个全可微端到端架构，将世界空间 3D 运动分解为场景几何、相机自运动与逐像素物体运动，并可用合成序列、有位姿 RGB-D 视频与无标注野生视频等异构数据可扩展训练。在 TAPVid-3D 上较此前相机空间 3D 跟踪方法高 50% 以上（较并行的世界空间基线高 13% 以上），并在推理速度 50 倍以上的条件下匹配或超过领先的动态 3D 重建方法。未见代码链接。

## Project Applicability

- **3d-pipeline**: 动态场景的前馈 3D 点跟踪可补充 VGGT/深度链路的时序对应与动态轨迹估计；这是 2025 年论文的 replace 公告，非新作，先跟踪其后续开源与集成成本。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2507.12462`): 将点跟踪、单目深度与相机位姿统一为全可微端到端前馈架构，把世界空间 3D 运动分解为场景几何、相机自运动与逐像素物体运动，并支持异构数据训练。
- arXiv 摘要: TAPVid-3D 上较此前相机空间 3D 跟踪方法高 50% 以上（较世界空间基线高 13% 以上），推理比领先动态 3D 重建方法快 50 倍以上；本次为 replace 公告。

## Updates

- **2026-12-30 [code_released]**: code_released：henry123-boy/SpaTrackerV2 作为 2507.12462 实质代码登记（194 代码文件、1017 stars、GitHub 许可元数据 NOASSERTION）；原条目由 3.6 观察上调至 3.8。 ([link](https://github.com/henry123-boy/SpaTrackerV2))
- **2026-12-30 [arxiv_revision]**: arXiv v3 检测：2507.12462 出现 v3；未逐项深读修订内容，原条目维持 watchlist 3.6。 ([link](https://arxiv.org/abs/2507.12462v3))
