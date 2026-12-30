---
schema_version: 1
id: "r-20261225-0017"
title: "DIP-GS: Deep Image Prior For Gaussian Splatting Sparse View Recovery"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "4dgs-dynamic"]
url: "https://arxiv.org/abs/2508.07372"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2508.07372"
arxiv_version: 3
aliases: ["arxiv:2508.07372"]
related_ids: []
sources: ["arxiv_rss@2026-12-25", "arxiv_rss@2026-12-30"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# DIP-GS: Deep Image Prior For Gaussian Splatting Sparse View Recovery

- **ID**: `r-20261225-0017` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2508.07372
- **Code**: `none`

## One-Liner

DIP-GS 用 Deep Image Prior 网络在射线对齐的锚点视图分层高斯结构上生成高斯属性而非直接优化，以架构先验改善稀疏视角 3DGS 几何，并可扩展到动态 4D 重建。

## Summary

arXiv:2508.07372（cs.CV；本次 replace 公告）针对 3DGS 在稀疏视角下过拟合输入视图、新视角伪影的问题，提出 DIP-GS：不直接优化高斯，而用 Deep Image Prior（DIP）卷积网络生成高斯。它把高斯组织为射线对齐的分层结构——每个锚点视图的相机射线在递增深度上持有一小叠高斯，卷积网络生成其全部属性，使架构归纳偏置直接作用于场景几何、鼓励相邻射线间深度与外观一致。DIP-GS 可不用任何预训练模型，也可结合互补的预训练先验，并扩展到动态场景 4D 重建。大多数静态基准达到 SOTA PSNR，动态场景优于先前方法，同时产出标准高斯可实时 3DGS 渲染。摘要称接收后开源代码，目前未见链接。

## Project Applicability

- **3d-pipeline**: 稀疏视角（手机少图输入）下的 DIP 架构先验与射线对齐分层高斯可作 3DGS 初始化/正则化参考；仅摘要，代码与耗时未知。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2508.07372`): DIP-GS 用 DIP 卷积网络生成高斯属性，把高斯组织为沿锚点视图相机射线递增深度的分层堆叠，以架构归纳偏置改善稀疏视角几何与外观一致性。
- arXiv 摘要: 多数静态基准达 SOTA PSNR，动态场景 4D 重建优于先前方法，产出标准高斯可实时渲染；摘要称接收后开源；本次为 replace 公告。

## Updates

- **2026-12-30 [arxiv_revision]**: arXiv v3 检测：2508.07372 出现 v3；未逐项深读修订内容，原条目维持 watchlist 3.7。 ([link](https://arxiv.org/abs/2508.07372v3))
