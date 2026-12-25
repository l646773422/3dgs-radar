---
schema_version: 1
id: "r-20261225-0020"
title: "BlitzGS: City-Scale Gaussian Splatting at Lightning Speed"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization", "pruning-distillation"]
url: "https://arxiv.org/abs/2605.13794"
code_status: "released"
code_url: "https://github.com/AkierRaee/BlitzGS"
license: null
venue: null
arxiv_id: "2605.13794"
arxiv_version: 1
aliases: ["arxiv:2605.13794"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# BlitzGS: City-Scale Gaussian Splatting at Lightning Speed

- **ID**: `r-20261225-0020` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2605.13794
- **Code**: https://github.com/AkierRaee/BlitzGS (`released`, license: `unknown`)

## One-Liner

BlitzGS 以按索引奇偶分片（非空间块）的分布式 3DGS + 重要性评分剪枝、轻量 spawn gate 与距离 LOD/重要性 mask 修剪每视角活跃集，质量匹配基线而训练快近一个数量级（数十分钟）。

## Summary

arXiv:2605.13794（cs.GR/cs.CV；本次 replace 公告）针对城市级 3DGS 多 GPU 训练昂贵：每轮都需预处理、通信与光栅化过度稠密的图元，而每轮只有少部分贡献损失。BlitzGS 在三个耦合层级削减活跃高斯：系统层按索引奇偶而非空间块在 GPU 间分片（避免跨块冗余），每次渲染经一次跨 GPU 交换发送给 tile 所有者；模型层从 densification 两端控制种群——重要性评分遍历剪除冗余高斯、轻量 spawn gate 阻止预测不会存活的新候选、同一信号重加权密度控制；视图层用距离 LOD 门与重要性 mask 修剪每个相机的活跃集。在大规模基准上质量匹配近期基线，训练在数十分钟内完成、快近一个数量级。代码见 github.com/AkierRaee/BlitzGS。

## Project Applicability

- **3d-pipeline**: 多 GPU 分布式训练本身非管线重点，但其 spawn gate/重要性评分剪枝与距离 LOD 活跃集裁剪可借鉴到单卡训练与渲染冗余控制；代码已开源。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2605.13794`): BlitzGS 按索引奇偶分片避免跨块冗余，每次渲染一次跨 GPU 交换给 tile 所有者；重要性评分剪枝、spawn gate 提前拦截与密度控制重加权；距离 LOD 门与重要性 mask 修剪每相机活跃集。
- arXiv 摘要: 大规模基准质量匹配近期基线，训练快近一个数量级、数十分钟完成；代码 github.com/AkierRaee/BlitzGS；本次为 replace 公告。
