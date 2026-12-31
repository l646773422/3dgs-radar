---
schema_version: 1
id: "r-20261231-0015"
title: "Evaluating Compression Techniques for 3D Gaussian Splatting-based Immersive Scene Streaming over 5G/B5G Networks"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["compression-formats", "benchmarks-datasets"]
url: "https://arxiv.org/abs/2612.49141"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.49141"
arxiv_version: 1
aliases: ["arxiv:2612.49141"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Evaluating Compression Techniques for 3D Gaussian Splatting-based Immersive Scene Streaming over 5G/B5G Networks

- **ID**: `r-20261231-0015` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.49141
- **Code**: `none`

## One-Liner

论文在 free5GC 5G/B5G 用户面平台端到端评测 3DGS 沉浸式流媒体压缩交付：对比紧凑模型级传输与逐帧 PLY 序列，交付格式是端到端性能主导因素，压缩场景格式显著降低传输开销、下载时延与播放卡顿。

## Summary

摘要介绍面向 5G/B5G 的 3DGS 沉浸式场景流媒体压缩感知交付评估：在基于 free5GC 的 5G/B5G 用户面平台上，沿 Data Network–UPF–gNB/RAN–UE 路径比较应用层 HTTP 交付，对照紧凑模型级交付与动态场景重建为多份 PLY 的展开序列交付，分析压缩级别、交付格式、用户面转发、GTP 隧道、带宽与并发访问对端到端流式性能的影响。结果：交付格式是端到端行为主导因素，紧凑模型级表示与压缩场景格式降低传输开销、下载时间与播放中断，展开重建序列即使高带宽也较难扩展。属网络/系统评测，仅摘要口径。

## Project Applicability

- **3d-pipeline**: 支持把压缩容器/流式交付作为导出环节一等公民，展开 PLY 序列不适合作在线交付格式。
- **4dgs-spatial-platform**: 为动态 4DGS 走移动/WebXR 网络分发时优先传紧凑模型格式而非逐帧 PLY 序列提供实测依据；可作流式预算与格式选择参考。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：free5GC 5G/B5G 用户面平台沿 DN–UPF–gNB/RAN–UE 路径评测应用层 HTTP 交付，比较紧凑模型级与逐帧 PLY 序列
- 候选摘要：交付格式主导端到端表现；压缩场景格式降低传输开销、下载时间与卡顿，展开序列难以扩展
