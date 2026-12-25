---
schema_version: 1
id: "r-20261225-0037"
title: "LichtFeld Studio 0.5.5: GPU SLAM from Raw Video without COLMAP, LiDAR Capture and 4DGS Training"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.6
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "sfm-pose-free", "4dgs-dynamic", "compression-formats"]
url: "https://radiancefields.com/lichtfeld-studio-0-5-5-trains-splats-from-raw-video"
code_status: "released"
code_url: "https://github.com/MrNeRF/LichtFeld-Studio"
license: "GPL-3.0-or-later"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/lichtfeld-studio-0-5-5-trains-splats-from-raw-video"]
related_ids: []
sources: ["radiancefields.com@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# LichtFeld Studio 0.5.5: GPU SLAM from Raw Video without COLMAP, LiDAR Capture and 4DGS Training

- **ID**: `r-20261225-0037` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/lichtfeld-studio-0-5-5-trains-splats-from-raw-video
- **Code**: https://github.com/MrNeRF/LichtFeld-Studio (`released`, license: `GPL-3.0-or-later`)

## One-Liner

LichtFeld Studio 0.5.5 加入原生 GPU SLAM Capture 工作区：无需 COLMAP 从原始视频直接跟踪并训练 splats，支持 LiDAR+IMU 采集、多相机动画 splat 训练、Animated SOG 与 Open4DGS .trigsbin 导入导出，以及 FastGS 鱼眼光栅化。

## Summary

Radiance Fields（2026-12-23）：LichtFeld Studio 0.5.5 发布（GitHub MrNeRF/LichtFeld-Studio，GPLv3+）。新增 Capture 工作区与原生 GPU SLAM：从单段/多段视频或图像文件夹经裁剪、遮罩、跟踪到数据集，无需 COLMAP，含回环检测、全局 BA 与稠密深度融合，可在视口实时查看相机路径与点云；支持校准相机 rig、双鱼眼 360、拼接等距柱状 MP4，并读取 GoPro/Insta360/DJI 录制中内嵌运动数据；可将结果写为带 mask 的 COLMAP 数据集。同步多相机采集可训练为一个动画 splat（独立速度/循环/方向播放，可选/删/镜像/简化/与静态合并），支持导入/导出 Animated SOG 与 Open4DGS 的 .trigsbin（视频导出、Portal 发布、VR 与碰撞体暂不支持动画 splat）。新增 Tersus MVP-S1 采集支持（LiDAR+IMU+相机，可选 RTK/GNSS；1.5 km 户外回环轨迹误差无 RTK 0.45 m、有 RTK 0.14 m）与 LiDAR 训练 profile（平面 splat + 米制深度/法线监督）。FastGS 光栅化器可直接按鱼眼/畸变镜头渲染（此前 --undistort 把宽鱼眼拆成五个针孔视图）：三段鱼眼录制 RTX 4090 上比 3DGUT 快 1.6–1.9x、PSNR 高 0.7–0.8 dB。新增 skysphere 模式学习天空/远景；MRNF 策略重调；RTX 4080 训练 500 万 splats 峰值显存 2,654 MiB（原 4,950 MiB，CLI）/2,884（原 5,322，GUI）。需 NVIDIA GPU；源码在 Windows/Linux 免费构建，当前预编译 Windows 二进制经捐赠门户获取；支持 macOS 原生 Metal 与 Vulkan 训练后端在开发中。

## Project Applicability

- **3d-pipeline**: 原生 GPU SLAM（视频到位姿/点云，无需 COLMAP）+ 全局 BA + 稠密深度融合 + COLMAP 导出，与手机/单目随意视频的 3DGS 前处理链路高度相关，值得实测其无 COLMAP 路径的鲁棒性与速度；注意需 NVIDIA GPU 且为 GPLv3+ 桌面工具。
- **4dgs-spatial-platform**: Animated SOG 与 Open4DGS .trigsbin 的导入导出、动画 splat 的播放/编辑/合并，可作为动态 4DGS 资产格式与编辑链路的参考；但它不是 Web 渲染器。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields (Dec 23, 2026): v0.5.5 新增原生 GPU SLAM Capture 工作区，无需 COLMAP 从原始视频/多段视频/图像/360 采集跟踪并训练 splats，含回环检测、全局 BA、稠密深度融合与 COLMAP 数据集导出；读取 GoPro/Insta360/DJI 内嵌运动数据。
- 报道: 支持 Tersus MVP-S1 LiDAR+IMU+相机（1.5 km 回环误差 0.45 m，RTK 0.14 m）、同步多相机动画 splat、Animated SOG 与 Open4DGS .trigsbin 导入导出；FastGS 鱼眼光栅化较 3DGUT 快 1.6–1.9x、PSNR +0.7–0.8 dB（RTX 4090）。
- 报道: RTX 4080 训练 5M splats 峰值 2,654 MiB（原 4,950 MiB）；需 NVIDIA GPU，源码 Windows/Linux 免费构建，GPLv3+；发布页 github.com/MrNeRF/LichtFeld-Studio/releases/tag/v0.5.5。
