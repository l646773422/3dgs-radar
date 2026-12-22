---
schema_version: 1
id: "r-20261222-0006"
title: "playcanvas/engine PR #10402: fix: Remove one-sided SSAO outlines, space taps by the golden angle and clamp samples"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/playcanvas/engine/pull/10402"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10402", "url:https://github.com/playcanvas/engine/pull/10402"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10402: fix: Remove one-sided SSAO outlines, space taps by the golden angle and clamp samples

- **ID**: `r-20261222-0006` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10402

## One-Liner

PlayCanvas SSAO 修复：改用较近邻居取法线消除物体轮廓单像素暗边，采样改为黄金角分布并钳制，同时统一 WebGL2 与 WebGPU 的采样模式使两后端遮挡结果一致。

## Summary

PlayCanvas engine PR #10402 修复 SSAO 通道的五个问题。法线原先来自右/上邻居的前向差分，跨轮廓时会朝向表面间隙导致物体左/下（WebGL2）或左/上（WebGPU）出现单像素暗边；现每轴读取两侧邻居并选择深度更近者（屏幕边缘取屏内邻居），每像素增加两次深度读取。采样点由固定 10 圈改为黄金角分布，避免某些样本数下方向堆积导致的噪声起伏，并钳制样本。PR 使 WebGPU 采用与 WebGL2 相同的采样，声称两个后端现在渲染一致的遮挡结果。

## Project Applicability

- **4dgs-spatial-platform**: SSAO 是 PlayCanvas 后处理链路的一部分；若 Web 端 3DGS 舞台场景叠加网格道具或使用 SSAO 增强接触阴影，WebGL2/WebGPU 后端一致性与暗边修复可减少跨设备观感差异。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #10402 描述: 修复 SSAO 五个问题，法线改为从两侧邻居中选取深度更近者以移除轮廓单像素暗边，代价是每像素多两次深度读取。
- PR #10402 描述: 采样 taps 改为黄金角分布并钳制样本，避免固定 10 圈方案在 10/11/12/20/21 样本等数量下噪声起伏；WebGPU 改为与 WebGL2 相同采样。
