---
schema_version: 1
id: "r-20261218-0033"
title: "LargeGS: Efficient Gaussian Splatting Training for Large-Scale UAV Scene Reconstruction"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.9
target_projects: ["3d-pipeline"]
tags: ["reconstruction"]
url: "https://arxiv.org/abs/2612.23870"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.23870"
arxiv_version: 1
aliases: ["arxiv:2612.23870"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# LargeGS: Efficient Gaussian Splatting Training for Large-Scale UAV Scene Reconstruction

- **ID**: `r-20261218-0033` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.23870
- **Code**: `none`

## One-Liner

面向大规模场景的视图自适应主机卸载训练管线 LargeGS，在低于 4.3 GiB 显存下实现 1.53x–2.11x 训练提速。

## Summary

LargeGS 针对大规模 3DGS 主机内存卸载导致的频繁 PCIe 传输瓶颈，引入分解球谐梯度表示（每视图仅 6 个标量即可更新 48 个颜色系数）和基于谱系的密度控制重建机制。在 Mill19 Building 上将训练时间由 59.7 分钟压缩至 28.3 分钟且平均峰值显存低于 4.3 GiB，并可在单卡工作站训练 2990 万高斯的场景。

## Project Applicability

- **3d-pipeline**: 大场景单卡低显存训练的工程技巧（尤其是分解球谐梯度卸载）值得在显存受限机器上借鉴。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：Mill19 Building 训练耗时 59.7→28.3 分钟，峰值显存 <4.3 GiB，较同策略卸载基线快 1.53–2.11x。
