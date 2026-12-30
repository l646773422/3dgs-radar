---
schema_version: 1
id: "r-20261230-0015"
title: "4DAnyone: Create Anyone in 4D from a Casual Monocular Video"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "reconstruction"]
url: "https://arxiv.org/abs/2608.20335"
code_status: "placeholder"
code_url: "https://4danyone.github.io"
license: null
venue: null
arxiv_id: "2608.20335"
arxiv_version: 1
aliases: ["arxiv:2608.20335"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# 4DAnyone: Create Anyone in 4D from a Casual Monocular Video

- **ID**: `r-20261230-0015` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2608.20335
- **Code**: https://4danyone.github.io (`placeholder`, license: `unknown`)

## One-Liner

4DAnyone 从无标定单目随手视频重建 4D 人体：参考上下文打包（O(1) 复杂度）与目标上下文路由缓解多视角视频扩散上下文瓶颈，生成多视角一致视频后提升为 4DGS，在 DNA-Rendering/DyMVHumans 提升新视角质量与下游 4DGS 重建。

## Summary

摘要针对相机可控视频扩散生成数十个目标视角时受单次 DiT 前向容量限制、分组后参考上下文 O(N) 增长与目标组间无法交换信息导致全局结构漂移的问题：Reference Context Packing (RCP) 将增长参考视角压成固定长度混合分辨率上下文（O(1) 参考复杂度），Target Context Routing (TCR) 在去噪中轮换目标视角分组共享上下文；并用游戏引擎构建 MVGameHuman 数据集联合光场与野外视频训练，生成的视频提升为 4DGS。DNA-Rendering 与 DyMVHumans 上新视角视频质量与下游 4DGS 重建优于先前方法，展示野外泛化；项目页称提供视频与源码。属生成式 4D 人体路线，仅摘要口径。

## Project Applicability

- **4dgs-spatial-platform**: 无标定单目视频→多视角视频→4DGS 流程可作随手拍 4D 内容参考；但为人体生成式扩散，属降优先级方向，需评估计算成本。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：RCP 压缩参考视角到固定长度混合分辨率上下文（O(1)），TCR 轮换目标视角分组共享上下文
- 候选摘要：MVGameHuman 数据集；DNA-Rendering/DyMVHumans 上 NVS 与下游 4DGS 重建优于先前方法
