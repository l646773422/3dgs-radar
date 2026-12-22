---
schema_version: 1
id: "r-20261222-0012"
title: "colmap/colmap datasets-tum-dynamic-v1: TUM Dynamic SfM benchmark v1"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.3
target_projects: ["3d-pipeline"]
tags: ["benchmarks-datasets", "calibration", "4dgs-dynamic", "sfm-pose-free"]
url: "https://github.com/colmap/colmap/releases/tag/datasets-tum-dynamic-v1"
code_status: "not_applicable"
code_url: "https://github.com/colmap/colmap/releases/tag/datasets-tum-dynamic-v1"
license: "CC BY 4.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#release:datasets-tum-dynamic-v1", "url:https://github.com/colmap/colmap/releases/tag/datasets-tum-dynamic-v1"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap datasets-tum-dynamic-v1: TUM Dynamic SfM benchmark v1

- **ID**: `r-20261222-0012` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/releases/tag/datasets-tum-dynamic-v1
- **Code**: https://github.com/colmap/colmap/releases/tag/datasets-tum-dynamic-v1 (`not_applicable`, license: `CC BY 4.0`)

## One-Liner

COLMAP 发布 TUM Dynamic SfM 基准数据包 v1：8 个动态序列、1493 张 640×480 RGB 图像（762.3 MiB），提供 MoCap 插值真值位姿并每 5 帧采样，用于动态场景位姿/重建评测。

## Summary

COLMAP 在 GitHub Release 发布 TUM Dynamic（`tum-dynamic`）重建基准 v1 数据包：基于 TUM RGB-D 的 8 个 Freiburg3 Dynamic Objects 序列（sitting/walking × halfsphere/rpy/static/xyz），保留原始 640×480 已去畸变 PINHOLE RGB PNG，去除深度图与加速度计日志。以 GT MoCap 位姿经线性平移与四元数 SLERP 插值到 RGB 时间戳，剔除 MoCap 范围外或间隙 >0.1 s 的帧，并每 5 帧采样（约 6 Hz，每场景 141–252 张）。包内嵌入 CC BY 4.0 许可、README、清单与逐场景 scene.json/poses.txt，可通过 `download.py --datasets tum-dynamic` 下载并用 `evaluate.py` 评测。

## Project Applicability

- **3d-pipeline**: 提供带 MoCap 真值位姿的动态场景 SfM/重建基准与统一下载评测入口，可用于检验手机随意拍摄动态场景时的位姿估计与重建鲁棒性；CC BY 4.0 许可便于纳入内部基准集。

## Verification & Evidence

- **Read Depth**: `deep`
- Release 说明: 含 8 个 TUM RGB-D Freiburg3 Dynamic 序列（sitting/walking × halfsphere/rpy/static/xyz），共 1493 张未修改的 640×480 去畸变 RGB PNG，舍去深度图与加速度计日志，总量 762.3 MiB。
- Release 说明: 以线性平移 + 四元数 SLERP 将 MoCap world_from_camera 真值位姿插值到 RGB 时间戳，剔除超出 MoCap 跨度或间隙 >0.1 s 的帧；每 5 帧采样，每场景 141–252 张。
- Release 说明: 嵌入 TUM_DYNAMIC_LICENSE（CC BY 4.0）、README、manifest 与逐场景 scene.json/poses.txt；通过 `python download.py --datasets tum-dynamic` 下载并使用 `evaluate.py` 评测。
- GitHub 元数据 (`colmap/colmap`): 仓库 13508 stars、2280 forks、C++，License 字段 NOASSERTION，Updated 2026-12-21。
