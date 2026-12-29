---
schema_version: 1
id: "r-20261229-0008"
title: "QuickZeck 1.3.5 adds 4D Gaussian splat playback and point cloud viewing"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.2
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "web-xr-webgpu", "ecosystem-tooling"]
url: "https://radiancefields.com/quickzeck-1-3-5-adds-4d-gaussian-splat-playback"
code_status: "not_applicable"
code_url: null
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/quickzeck-1-3-5-adds-4d-gaussian-splat-playback"]
related_ids: []
sources: ["radiancefields.com@2026-12-29"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2026-12-29T05:45:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# QuickZeck 1.3.5 adds 4D Gaussian splat playback and point cloud viewing

- **ID**: `r-20261229-0008` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/quickzeck-1-3-5-adds-4d-gaussian-splat-playback

## One-Liner

付费桌面查看器 QuickZeck 1.3.5（Windows/macOS，$23.50 起）新增 4DGS 播放：支持动画 SOG（.ASOG）与 Open4DGS 的 .TRIGSBIN，PLY 序列需 WebGPU 按帧率播放；并加入 LAS/LAZ/E57 点云查看与 360° 背景。

## Summary

QuickZeck 1.3.5 是本地桌面高斯/点云查看器（Quick Look 式 Alt+Q / Option+Q 预览，数据不离开本机），静态 3DGS 支持 .PLY、.SOG、.SPZ。本版新增三类动态 splat 播放：.ASOG 动画 SOG 与 Open4DGS 的 .TRIGSBIN 打开即播、支持 0.1x 慢放与自由相机；PLY 序列从每帧一个 .ply 的文件夹按选定帧率播放但依赖 WebGPU（无 WebGPU 仅显示首帧）。同期加入 LAS/LAZ/E57 与点云 PLY（自动识别）及 COLMAP 稀疏模型相机，支持按高度/距离/亮度着色、WebGPU 下最高 1000 万点（无 WebGPU 300 万）、裁剪、ghost wall 透明度、自动环绕、坐标轴与 360° 背景。要求 64 位 Windows 10+ 或 macOS 14+（Apple Silicon/Intel）及支持 WebGL 2.0 的 GPU；macOS 构建未签名需按说明绕过 Gatekeeper；Gumroad 定价 $23.50 起。

## Project Applicability

- **4dgs-spatial-platform**: 桌面端 4DGS 播放（ASOG 动画 SOG、Open4DGS TRIGSBIN）与 WebGPU 依赖策略值得参考，特别是 PLY 帧序列无 WebGPU 降级为首帧的行为；闭源付费工具，无法直接复用代码。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields（2026-12-28）：QuickZeck 1.3.5 为 Windows/macOS 桌面查看器加入 4DGS 播放，支持动画 SOG（.ASOG）与 Open4DGS .TRIGSBIN 打开即播、自由相机与 0.1x 慢放；PLY 帧序列需 WebGPU，无则仅首帧。
- 页面：静态 3DGS 支持 .PLY/.SOG/.SPZ；新增 LAS/LAZ/E57、点云 PLY 与 COLMAP 稀疏相机，按高度/距离/亮度着色，WebGPU 最高 1000 万点（无 WebGPU 300 万），含裁剪/ghost wall/360° 背景。
- 页面：要求 Windows 10+ 或 macOS 14+ 与 WebGL 2.0 GPU；macOS 构建未签名需绕过 Gatekeeper；Gumroad 定价 $23.50 起。
