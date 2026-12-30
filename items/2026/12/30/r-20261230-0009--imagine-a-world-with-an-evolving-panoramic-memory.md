---
schema_version: 1
id: "r-20261230-0009"
title: "Imagine a World with an Evolving Panoramic Memory"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.47188"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.47188"
arxiv_version: 1
aliases: ["arxiv:2612.47188"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Imagine a World with an Evolving Panoramic Memory

- **ID**: `r-20261230-0009` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.47188
- **Code**: `none`

## One-Liner

GenFusion360 用演化全景记忆维护稀疏全景集合，扩散模型联合生成/修订全景内容，同一前馈重建模型再把全景记忆转换为可探索 3D 高斯场景，支持新观测或编辑引导的场景修正。

## Summary

摘要提出通过演化全景记忆生成并渐进修订可探索 3D 场景：记忆由不同相机中心的少量全景组成，保留图像空间外观并提供覆盖、视差与互补可见性；给定无位姿透视照片，前馈模型先重建初始场景并引导扩散模型联合生成全景；探索过程中扩散模型联合修订相关全景并生成新全景，新输入图像（捕获或编辑）可引导场景记忆修订，保留记忆提供外观上下文；同一重建模型再将全景记忆前馈转换为可探索 3D 高斯场景。实验显示新视角质量与场景覆盖提升，并能在新观测到达时修正生成内容。属生成式路线，仅摘要口径，未见代码链接。

## Project Applicability

- **3d-pipeline**: 无位姿照片→前馈初始重建→全景生成/修订→3DGS 的拼接思路可作内容补全参考；生成质量与时序一致性未见开源。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：演化全景记忆由稀疏全景组成，扩散模型联合生成/修订全景，前馈模型前向转换为 3D Gaussian 场景
- 候选摘要：新输入（捕获或编辑）可引导记忆修订，实验称新视角质量与覆盖提升
