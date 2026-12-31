---
schema_version: 1
id: "r-20261231-0009"
title: "Multi-Light Relightable Gaussian Splatting with Phong Reflectance from in-the-wild images"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.3
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "reconstruction"]
url: "https://arxiv.org/abs/2612.47945"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.47945"
arxiv_version: 1
aliases: ["arxiv:2612.47945"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Multi-Light Relightable Gaussian Splatting with Phong Reflectance from in-the-wild images

- **ID**: `r-20261231-0009` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.47945
- **Code**: `none`

## One-Liner

MR-GS 从 in-the-wild 照片重建可重打光 3DGS：用多光源近似替代环境贴图、以 Phong 反射模型与物理感知正则解耦光照与材质，NeRF-OSR 上重打光质量优于 SOTA 且渲染显著更快。

## Summary

摘要提出 MR-GS（Multi-Light Relightable Gaussian Splatting）：针对从无控光照照片集合重建可重打光 3D 场景时环境贴图照明欠定、不稳定与采集条件不一致的问题，用多个光源近似光照，并以简单的 Phong 反射模型表示场景属性，辅以物理感知正则确保合理材质-光照分解。在 NeRF-OSR 基准上定量与定性均优于现有方法，且渲染速度显著更高。仅摘要口径，未见代码链接。

## Project Applicability

- **4dgs-spatial-platform**: 野外采集 3DGS 资产的轻量重打光方案（多光源+Phong，比环境贴图更稳定）；可关注其材质-光照分解正则，暂无代码。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：多光源近似光照 + Phong 反射模型 + 物理感知正则，解决环境贴图在 in-the-wild 下欠定问题
- 候选摘要：NeRF-OSR 上重打光定量/定性超越 SOTA 且渲染速度显著更高；未见代码链接
