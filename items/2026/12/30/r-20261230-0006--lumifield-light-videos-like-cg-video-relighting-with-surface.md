---
schema_version: 1
id: "r-20261230-0006"
title: "LumiField: Light Videos Like CG - Video Relighting with Surface-Aligned Irradiance Fields"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["relighting-appearance", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.46125"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.46125"
arxiv_version: 1
aliases: ["arxiv:2612.46125"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# LumiField: Light Videos Like CG - Video Relighting with Surface-Aligned Irradiance Fields

- **ID**: `r-20261230-0006` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.46125
- **Code**: `none`

## One-Liner

LumiField 以表面响应条件化的辐照度场（Light layer）驱动冻结视频扩散 Transformer，实现视频重打光的光位/颜色/强度/多光源可控编辑，并定义 RPDE 指标，PSNR 较最佳基线 +5.41 dB。

## Summary

摘要显示 LumiField 要让捕获视频获得 CG 式打光控制：统一 Light layer 用单位反照率 Lambertian 表面的出射漫射辐射度 E/π 表示目标光照，使空间衰减、颜色与可见性独立于表面反射率；独立监督的构建塔由场景几何与目标光参数预测该响应，跨帧场景记忆查询几何相关光照；light condition adapter 再把光场编码为空间对齐特征残差送入冻结视频扩散 Transformer，源视频路径提供外观与运动。共享接口支持光位、颜色、强度、多光源与不同发光体设置编辑；提出 Relative Photometric Displacement Error (RPDE) 抵抗光度捷径。实验较各指标最佳基线 PSNR +5.41 dB、RPDE 降超 50%。与 3DGS 无直接耦合，仅摘要口径。

## Project Applicability

- **4dgs-spatial-platform**: 视频扩散重打光路线；Light layer 辐照度条件与 RPDE 评测思路可关注，但非高斯表示，与 WebXR 3DGS 资产管线距离较远。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：Light layer 以 E/π 表示目标照明，light condition adapter 注入冻结视频扩散 Transformer
- 候选摘要：PSNR +5.41 dB、RPDE 降超 50%，支持光位/颜色/强度/多光源编辑
