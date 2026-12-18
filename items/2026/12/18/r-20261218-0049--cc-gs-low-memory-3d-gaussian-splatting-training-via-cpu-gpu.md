---
schema_version: 1
id: "r-20261218-0049"
title: "CC-GS: Low-Memory 3D Gaussian Splatting Training via CPU-GPU Block-Wise Context Compositing"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.6
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.21286"
code_status: "none"
code_url: null
license: null
venue: "NeurIPS 2026"
arxiv_id: "2612.21286"
arxiv_version: 1
aliases: ["arxiv:2612.21286"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# CC-GS: Low-Memory 3D Gaussian Splatting Training via CPU-GPU Block-Wise Context Compositing

- **ID**: `r-20261218-0049` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.21286
- **Code**: `none`
- **Venue**: NeurIPS 2026

## One-Liner

NeurIPS 2026 论文，提出基于 CPU-GPU 分块上下文合成的低显存 3DGS 训练框架 CC-GS，峰值显存全程低于 2 GB 且保持全图损失无损。

## Summary

CC-GS 将高斯划分为容量受限的块，每视角分两遍处理：轻量遍缓存非当前优化块的逐像素颜色与剩余透射率上下文，可微遍逐块更新同时保留完整全图损失监督，并通过异步 CPU-GPU 流水线隐藏传输与 CPU 更新延迟。在标准基准上所有场景峰值显存均低于 2 GB、渲染质量与标准 3DGS 持平，数据集级训练慢速不超过 1.54x。

## Project Applicability

- **3d-pipeline**: 对笔记本/消费级低显存设备本地训练高密 3DGS 极具实用意义。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：双遍分块上下文缓存 + 异步 CPU-GPU 流水线，所有基准场景峰值显存 <2 GB，最大慢速仅 1.54x。
