---
schema_version: 1
id: "r-20261222-0013"
title: "colmap/colmap datasets-bonn-dynamic-v1: Bonn Dynamic SfM benchmark v1"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["benchmarks-datasets", "calibration", "4dgs-dynamic", "sfm-pose-free"]
url: "https://github.com/colmap/colmap/releases/tag/datasets-bonn-dynamic-v1"
code_status: "not_applicable"
code_url: "https://github.com/colmap/colmap/releases/tag/datasets-bonn-dynamic-v1"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#release:datasets-bonn-dynamic-v1", "url:https://github.com/colmap/colmap/releases/tag/datasets-bonn-dynamic-v1"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap datasets-bonn-dynamic-v1: Bonn Dynamic SfM benchmark v1

- **ID**: `r-20261222-0013` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/releases/tag/datasets-bonn-dynamic-v1
- **Code**: https://github.com/colmap/colmap/releases/tag/datasets-bonn-dynamic-v1 (`not_applicable`, license: `NOASSERTION`)

## One-Liner

COLMAP 发布 Bonn Dynamic SfM 基准数据包 v1：8 个动态序列、1119 张 640×480 RGB 图像（475.5 MiB），以 OptiTrack MoCap 位姿经 SLERP 插值与手眼变换生成真值 poses.txt。

## Summary

COLMAP 发布 Bonn Dynamic（`bonn-dynamic`）重建基准 v1 数据包：基于 Bonn RGB-D Dynamic Dataset 的 8 个标准动态评测序列（balloon/balloon2、crowd/crowd2、moving_nonobstructing_box 两版本、person_tracking 两版本），保留原始 640×480 OPENCV 相机模型 RGB PNG，去除深度图。官方 OptiTrack Prime 13 MoCap 位姿经线性平移与四元数 SLERP 插值到 RGB 时间戳，剔除 MoCap 范围外或间隙 >0.1 s 的帧，并施加官方 marker 到光学相机的手眼变换生成光学相机世界到相机位姿；每 5 帧采样（约 6 Hz，每场景 88–187 张）。包内嵌入 README、manifest 与逐场景 scene.json/poses.txt，可通过 `download.py --datasets bonn-dynamic` 下载。

## Project Applicability

- **3d-pipeline**: 补充动态场景 SfM/重建基准，带官方手眼变换的精确 MoCap 位姿，可用于验证动态环境下相机位姿估计与重建管线；与 TUM Dynamic 基准配套使用可覆盖室内人物/物体动态场景。

## Verification & Evidence

- **Read Depth**: `abstract`
- Release 说明: 含 Bonnr RGB-D Dynamic 8 个动态序列，共 1119 张原始 640×480 OPENCV 模型 RGB PNG，舍去深度图，总量 475.5 MiB。
- Release 说明: 以线性平移 + 四元数 SLERP 将 OptiTrack Prime 13 MoCap 位姿插值到 RGB 时间戳，并施加官方手眼变换 T_world_from_camera = T_ros @ T_gt @ T_ros @ Polar(T_m)，每 5 帧采样（约 6 Hz，每场景 88–187 张）。
- Release 说明: 包内嵌入 BONN_DYNAMIC_README、manifest 与逐场景 scene.json/poses.txt；通过 `python download.py --datasets bonn-dynamic` 下载评测。
