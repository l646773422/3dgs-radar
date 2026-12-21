---
schema_version: 1
id: "r-20261221-0007"
title: "Lens Studio 5.26 Imports Static Gaussian Splats as GSAF"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["compression-formats", "4dgs-dynamic", "ecosystem-tooling"]
url: "https://radiancefields.com/lens-studio-5-26-imports-static-splats-as-gsaf"
code_status: "not_applicable"
code_url: "https://lensstudio.com/download/v5-26-0"
license: null
venue: "Lens Studio 5.26"
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/lens-studio-5-26-imports-static-splats-as-gsaf"]
related_ids: []
sources: ["radiancefields.com@2026-12-21"]
first_seen: "2026-12-21T02:15:39Z"
last_seen: "2026-12-21T02:15:39Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Lens Studio 5.26 Imports Static Gaussian Splats as GSAF

- **ID**: `r-20261221-0007` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/lens-studio-5-26-imports-static-splats-as-gsaf
- **Code**: https://lensstudio.com/download/v5-26-0 (`not_applicable`, license: `unknown`)
- **Venue**: Lens Studio 5.26

## One-Liner

Snap Lens Studio 5.26 将静态 PLY 默认导入为单关键帧 GSAF，并以 4–16 bit 逐属性压缩和 5.23 起的 CRISP 帧间压缩统一静态/动态 4DGS 资产管线。

## Summary

Lens Studio 5.26 将静态 PLY 文件默认导入为单关键帧 GSAF（Gaussian Splatting Animation Frames）资产，使静态与动画高斯点云共享同一资产类型；GSAF 导入提供 4–16 bit 逐属性压缩，并暴露 Active Frame、Auto Play 与 FPS 字段。Lens Studio 5.23 引入的 CRISP 帧间压缩据称可将 GSAF 体积缩小约 14 倍、平均位置误差约 0.04%、单帧解码低于 2ms；SuperSplat 3.9 也支持把 GSAF 4D splats 作为时间线序列导入。该动态格式与压缩参数对 `4dgs-spatial-platform` 的流式 4DGS 容器设计有参考价值，但属于闭源商业工具链。

## Project Applicability

- **3d-pipeline**: 可关注 GSAF 导出与 SuperSplat 3.9 时间线互操作，作为动态资产交付格式的参考；当前工具链闭源且未提供开放编解码细节。
- **4dgs-spatial-platform**: GSAF 的逐属性 4–16 bit 压缩、CRISP 帧间压缩与帧选择/FPS 控制可作为动态 4DGS 容器与流式加载设计的对照；需评估能否借鉴到开放 Web 播放管线。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 报道: Lens Studio 5.26 默认将静态 PLY 导入为单关键帧 GSAF 资产，统一静态与动画 splat 资产路径。
- 报道: GSAF 导入提供 4–16 bit 逐属性压缩滑块；5.23 引入的 CRISP 帧间压缩宣称约 14× 体积缩减、约 0.04% 平均位置误差与每帧 <2ms 解码。
- 报道: SuperSplat 3.9 已支持将 GSAF 4D splats 作为时间线序列导入，Lens Studio 5.26 面向 macOS Apple silicon 与 Windows。
