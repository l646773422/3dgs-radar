---
schema_version: 1
id: "r-20261221-0025"
title: "Panoramic 3D Gaussian Splatting Compression via Spherical RD-Guided SH Reallocation"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.4
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["compression-formats", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.25493"
code_status: "released"
code_url: "https://github.com/PPMYfly/SCP-GS"
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["arxiv:2612.25493"]
related_ids: ["r-20261218-0002", "r-20261218-0035"]
sources: ["radiancefields.com@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-21T05:39:06Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Panoramic 3D Gaussian Splatting Compression via Spherical RD-Guided SH Reallocation

- **ID**: `r-20261221-0025` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.25493
- **Code**: https://github.com/PPMYfly/SCP-GS (`released`, license: `unknown`)

## One-Liner

Panoramic 3DGS 压缩框架针对原生 ERP 渲染，以球面率失真引导的可逆 SH 频带重分配补偿全景非均匀采样，在 43 个全景场景上较能量法节省 11.02% WS-PSNR 码率，代码已开源。

## Summary

该论文提出首个面向全景 3D Gaussian Splatting 的专用压缩框架，在原生等距柱状投影（ERP）渲染下显式考虑全景渲染特性。针对仅按 SH 系数能量分配容量的方案无法反映全景渲染贡献，以及 ERP 非均匀采样导致像素域与球面域失真失配的问题，提出球面率失真（RD）引导的 SH 容量重分配策略：在离线闭环中以球面足迹对重建误差加权，并在 SH 频带间执行可逆交换与重分配。作者在 43 个全景场景上报告完整管线优于现有 3DGS 压缩方法，相较基于能量的 SH 分配在 WS-PSNR 指标上节省 11.02% 码率。源码位于 https://github.com/PPMYfly/SCP-GS 。

## Project Applicability

- **3d-pipeline**: 其按球面足迹加权率失真并做可逆 SH 频带交换的思路可借鉴到 3DGS 压缩/量化后处理；代码已开源，可评估在球面或广角采集场景的码率收益。
- **4dgs-spatial-platform**: 面向 360° 全景/ERP 渲染的 SH 容量重分配策略可为全景 3DGS 流式传输与压缩格式设计提供参考；当前针对静态全景 3DGS，尚未覆盖动态 4DGS。

## Verification & Evidence

- **Read Depth**: `abstract`
- Radiance Fields 论文页 (2026-12-17): 提出面向原生 ERP 渲染的全景 3DGS 压缩框架，以球面率失真引导的 SH 容量重分配在离线闭环中执行可逆 SH 频带交换，补偿 ERP 非均匀采样失真失配。
- 论文摘要: 43 个全景场景上相对基于能量的 SH 分配在 WS-PSNR 上节省 11.02% 码率，代码位于 https://github.com/PPMYfly/SCP-GS （arXiv:2612.25493）。
