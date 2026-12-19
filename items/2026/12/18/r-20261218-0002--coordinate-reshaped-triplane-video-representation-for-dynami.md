---
schema_version: 1
id: "r-20261218-0002"
title: "Coordinate-Reshaped Triplane Video Representation for Dynamic Gaussian Splatting Compression"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["4dgs-dynamic", "compression-formats"]
url: "https://arxiv.org/abs/2612.27421"
code_status: "none"
code_url: null
license: null
venue: "CVPR 2026 Workshops (3DMV)"
arxiv_id: "2612.27421"
arxiv_version: 1
aliases: ["arxiv:2612.27421"]
related_ids: []
sources: ["arxiv_rss@2026-12-18", "arxiv_rss@2026-12-19"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-19T02:07:21Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Coordinate-Reshaped Triplane Video Representation for Dynamic Gaussian Splatting Compression

- **ID**: `r-20261218-0002` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.27421
- **Code**: `none`
- **Venue**: CVPR 2026 Workshops (3DMV)

## One-Liner

CVPR 2026 Workshop 论文，提出基于轻量查找表（LUT）的坐标重塑三平面视频表示，提升动态 3DGS 的 2D 视频编码压缩效率。

## Summary

针对定分辨率三平面在动态 3DGS 压缩中密集区特征混叠、稀疏区利用率低的问题，论文根据局部场景复杂度自适应重塑 3D 锚点投影坐标，并用极小开销的 LUT 存储坐标映射。为解决刷新周期内 LUT 更新带来的时序抖动，方法将三平面特征映射到统一坐标空间并施加跨更新一致性损失，在保持新视角渲染质量的同时提升动态 3DGS 压缩率。

## Project Applicability

- **3d-pipeline**: 可作为动态资产导出与码率优化的压缩参考方案。
- **4dgs-spatial-platform**: 面向标准 2D 视频流解码管线的动态 4DGS 压缩思路，适合浏览器端借助硬件视频解码传输动态体积内容。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：通过轻量 LUT 自适应重塑三平面锚点投影，并引入跨 LUT 更新一致性损失以兼容 2D 视频压缩。
