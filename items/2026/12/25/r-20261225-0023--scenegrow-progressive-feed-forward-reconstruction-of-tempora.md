---
schema_version: 1
id: "r-20261225-0023"
title: "SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.1
target_projects: ["3d-pipeline"]
tags: ["4dgs-dynamic", "reconstruction"]
url: "https://arxiv.org/abs/2612.34448"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.34448"
arxiv_version: 2
aliases: ["arxiv:2612.34448"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SceneGrow: Progressive Feed-Forward Reconstruction of Temporally Consistent Driving Scenes

- **ID**: `r-20261225-0023` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.34448
- **Code**: `none`

## One-Liner

SceneGrow 用渐进式全局高斯场景生长（静态背景 + 规范化动态实例）累积各 clip 前馈重建，并由多阶段前馈 refiner 用图像特征/渲染残差/深度关系/光度梯度预测有界几何外观修正，提升长驾驶序列跨 clip 一致性。

## Summary

arXiv:2612.34448（cs.CV；本次 replace 公告）针对长驾驶序列重建需跨时间 clip 保持连贯：独立前馈预测在 clip 间会不一致，逐场景优化成本高。SceneGrow 结合渐进式全局高斯场景生长与多阶段前馈细化：clip 级重建累积到公共静态背景与规范化动态实例中，保留已有空间支撑同时接纳新观测内容；refiner 由多视角图像特征、渲染残差、深度关系与光度梯度线索预测有界的几何与外观更新。离线优化的高斯属性提供参数空间监督并辅以图像空间监督；推理时冻结所有网络权重，用六次前馈 pass 预测场景修正。在驾驶序列上考察重建保真与跨 clip 连续性，并用 Argoverse 2 定性评估跨数据集迁移。未见代码链接。

## Project Applicability

- **3d-pipeline**: 其全局场景生长、clip 级累积与固定权重多 pass refiner 对长视频/多片段 3DGS 重建的拼接一致性有参考；场景为驾驶数据，需评估对手机随意拍摄序列的迁移性与算力。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.34448`): SceneGrow 将 clip 级前馈重建累积到公共静态背景与规范化动态实例中，refiner 用多视角图像特征、渲染残差、深度关系与光度梯度线索预测有界几何外观更新，推理时冻结网络权重做六次前馈 pass。
- arXiv 摘要: 在驾驶序列上考察重建保真与跨 clip 连续性，并用 Argoverse 2 定性评估跨数据集迁移；本次为 replace 公告。

## Updates

- **2026-12-30 [arxiv_revision]**: arXiv v2 检测：2612.34448 出现 v2；未逐项深读修订内容，原条目维持 watchlist 3.1。 ([link](https://arxiv.org/abs/2612.34448v2))
