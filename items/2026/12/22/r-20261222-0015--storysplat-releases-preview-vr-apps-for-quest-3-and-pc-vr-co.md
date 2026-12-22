---
schema_version: 1
id: "r-20261222-0015"
title: "StorySplat Releases Preview VR Apps for Quest 3 and PC VR; Companion 0.4.8 Adds Solid Surfaces Training"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.6
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["web-xr-webgpu", "ecosystem-tooling", "reconstruction", "filtering-denoising"]
url: "https://radiancefields.com/storysplat-releases-its-first-vr-apps-as-previews"
code_status: "released"
code_url: "https://discover.storysplat.com/downloads"
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/storysplat-releases-its-first-vr-apps-as-previews"]
related_ids: []
sources: ["radiancefields.com@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# StorySplat Releases Preview VR Apps for Quest 3 and PC VR; Companion 0.4.8 Adds Solid Surfaces Training

- **ID**: `r-20261222-0015` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/storysplat-releases-its-first-vr-apps-as-previews
- **Code**: https://discover.storysplat.com/downloads (`released`, license: `unknown`)

## One-Liner

StorySplat 发布 Quest 3 与 PC VR 预览版 VR 应用（可读 SOG/LOD/PLY/compressed PLY/.splat），Companion 0.4.8 新增 Solid surfaces 训练、iPhone LiDAR/Android ToF/Quest 3 传感器深度与 PortalCam .xbin 导入。

## Summary

StorySplat 发布首批预览 VR 应用：Meta Quest 3/3S 版 0.2.2 通过 USB 侧载，可用前置摄像头与头显深度扫描房间、标记表面覆盖情况并经 Wi-Fi 发送到 Companion；Discover in VR 以环状排列公共场景，支持 SOG、LOD、PLY、compressed PLY 与 .splat 格式。PC VR 版使用 PC GPU 渲染并支持 Virtual Desktop/Link/Air Link/SteamVR。两版均支持导览、热点、传送门、手部捏合选择。Companion 0.4.8 新增 Solid surfaces 训练（将 splat 贴平到所在表面并沿视线聚合，宣称侧视雾化减少 2.5–10 倍，代价 0–0.3 dB），可用 iPhone LiDAR、Android ToF 或 Quest 3 传感器深度，并可将原始 PortalCam .xbin 转为可训练扫描；Capture 0.4.8 在 Android ToF 机型记录实测深度；storysplat-viewer 2.19.0 新增 getSplatEntity/getCamera/setCameraInputSuppressed。四项均为免费预览。

## Project Applicability

- **3d-pipeline**: Companion 0.4.8 结合手机/头显传感器深度放置表面并抑制侧视雾化，PortalCam .xbin 原始数据转训练扫描，可作为移动采集后处理与多源数据接入的参考。
- **4dgs-spatial-platform**: 原生 Quest 3/PC VR 客户端与 PlayCanvas 浏览器编辑器形成采集—浏览链路，覆盖 SOG/compressed PLY 等格式与手部交互；Solid surfaces 与头显传感器深度对 4DGS 空间平台的端上重建与显示质量有参考价值。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 报道 (2026-12-20): StorySplat 发布 Quest 3/3S 与 PC VR 预览应用（0.2.2），Quest 端可扫描房间并发送到 Companion，Discover in VR 支持读取 SOG、LOD、PLY、compressed PLY 与 .splat 文件，支持手部追踪捏合选择。
- 报道: Companion 0.4.8 新增 Solid surfaces 训练（将 splat 贴平表面并沿视线聚合，侧视雾化减少 2.5–10×，代价 0–0.3 dB），并可用 iPhone LiDAR、Android ToF 或 Quest 3 传感器深度替代运动估计深度。
- 报道: Companion 0.4.8 支持将原始 PortalCam .xbin 录制转为可训练扫描；Capture 0.4.8 在 Android ToF 机型记录实测深度；storysplat-viewer 2.19.0 新增 getSplatEntity()/getCamera()/setCameraInputSuppressed()，四项均免费预览。
