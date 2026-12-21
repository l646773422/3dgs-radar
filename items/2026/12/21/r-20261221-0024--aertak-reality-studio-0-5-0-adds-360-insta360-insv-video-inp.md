---
schema_version: 1
id: "r-20261221-0024"
title: "Aertak Reality Studio 0.5.0 Adds 360° Insta360 .insv Video Input"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.4
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "ecosystem-tooling"]
url: "https://radiancefields.com/aertak-reality-studio-0-5-0-adds-360-video-input"
code_status: "released"
code_url: "https://github.com/MiroRavaProj/Aertak-Reality-Studio/releases/tag/v0.5.0"
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/aertak-reality-studio-0-5-0-adds-360-video-input"]
related_ids: []
sources: ["radiancefields.com@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-21T05:39:06Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Aertak Reality Studio 0.5.0 Adds 360° Insta360 .insv Video Input

- **ID**: `r-20261221-0024` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/aertak-reality-studio-0-5-0-adds-360-video-input
- **Code**: https://github.com/MiroRavaProj/Aertak-Reality-Studio/releases/tag/v0.5.0 (`released`, license: `unknown`)

## One-Liner

Aertak Reality Studio 0.5.0 开源 3DGS 训练/重建应用新增 360° 视频输入（支持 Insta360 原始 .insv 与等距柱状视频），基于 EA SEED 的 PERF-GS，RTX 4090 上 116 帧约 74 秒生成 220 万 splat。

## Summary

Aertak Reality Studio 是开源应用，可把照片或视频帧转为 3D Gaussian splat 模型、正射影像与地表模型（支持带或不带 GPS），通过 Vulkan 或 Direct3D 12 运行于较新的 NVIDIA/AMD/Intel 显卡而无需 CUDA，底层使用 Electronic Arts SEED 开源的 Slang splat 训练器 PERF-GS。版本 0.5.0 新增 360° 视频输入，支持 Insta360 双镜头原始 .insv 文件（无需 Insta360 软件）与任意相机的等距柱状拼接视频，每帧按 360° 照片对齐并校验双镜头拼接、仅在相机移动时取帧；0.4.0 已加入普通视频输入（每时刻取最清晰帧）与面向 Apple silicon（macOS 26+）的 Mac 应用；错误 GPS 不再中断对齐（改用无 GPS 对齐，模型无坐标与真实尺寸）。README 报告 RTX 4090 上 116 视频帧约 1 分 14 秒得到 220 万 splat 模型；Mac 上大型训练与部分视频模型仍可能因显存不足失败（issue #34）。

## Project Applicability

- **3d-pipeline**: 其 360° 消费级相机视频输入（含原始 .insv）、自动抽帧与无 CUDA 的 Vulkan/D3D12 训练路径，与移动端/全景视频采集重建方向相关；可跟踪其 PERF-GS 训练器与 360° 对齐实现，评估接入 `3d-pipeline` 的可行性。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 报道 (2026-12-17): Aertak Reality Studio 0.5.0 新增 360° 视频输入（含 Insta360 原始双镜头 .insv 与等距柱状视频），基于 EA SEED 开源的 PERF-GS 训练器，经 Vulkan/Direct3D 12 运行且无需 CUDA。
- 报道: README 报告 RTX 4090 上 116 视频帧约 1 分 14 秒生成 220 万 splat 模型；0.4.0 加入视频输入与 Apple silicon Mac 应用；发布位于 github.com/MiroRavaProj/Aertak-Reality-Studio/releases/tag/v0.5.0。
