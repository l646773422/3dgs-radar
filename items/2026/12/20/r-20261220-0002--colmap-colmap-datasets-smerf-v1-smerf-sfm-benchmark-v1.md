---
schema_version: 1
id: "r-20261220-0002"
title: "colmap/colmap datasets-smerf-v1: SMERF SfM benchmark v1"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.3
target_projects: ["3d-pipeline"]
tags: ["benchmarks-datasets", "sfm-pose-free", "calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/releases/tag/datasets-smerf-v1"
code_status: "released"
code_url: "https://github.com/colmap/colmap/releases/tag/datasets-smerf-v1"
license: "CC-BY-4.0 (data) / Apache-2.0 (splits)"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#release:datasets-smerf-v1", "url:https://github.com/colmap/colmap/releases/tag/datasets-smerf-v1"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-20"]
first_seen: "2026-12-20T02:07:00Z"
last_seen: "2026-12-20T02:07:00Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# colmap/colmap datasets-smerf-v1: SMERF SfM benchmark v1

- **ID**: `r-20261220-0002` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/releases/tag/datasets-smerf-v1
- **Code**: https://github.com/colmap/colmap/releases/tag/datasets-smerf-v1 (`released`, license: `CC-BY-4.0 (data) / Apache-2.0 (splits)`)

## One-Liner

colmap/colmap 发布 datasets-smerf-v1：将 Zip-NeRF/SMERF 4 个去畸变大场景（6,109 张原图）与 MP-SfM 多重叠度切分打包为 3.46 GB 标准 SfM 基准。

## Summary

COLMAP 官方发布 `datasets-smerf-v1`（配套 COLMAP PR #5417），将 Zip-NeRF / SMERF 的 4 个去畸变大场景（`alameda`、`berlin`、`london`、`nyc`，共 6,109 张全分辨率原图）打包为开箱即用的 SfM 基准归档。相比上游 18.46 GB 原始包，该版本剔除冗余降采样金字塔（`images_2`/`images_4`/`images_8`）和未三角化 2D 关键点，在保留全部相机内参、位姿、3D 点与已三角化观测轨迹的同时将总下载体积压缩至 3.46 GB。归档同时提供全场景（`smerf`）及源自 `cvg/mpsfm`（CVPR 2025）的四档视角重叠度切分（`smerf-high`/`smerf-medium`/`smerf-low`/`smerf-minimal`），并附带 `scene.json`、`smerf_manifest.json`、`smerf_checksums.json` 校验清单与完整许可声明（数据 CC BY 4.0、切分定义 Apache 2.0）。

## Project Applicability

- **3d-pipeline**: 可直接作为 `3d-pipeline` 相机标定、增量/全局 SfM（COLMAP/GLOMAP）以及无位姿/前馈重建（VGGT/MASt3R）在低重叠度视角下的标准化评测集；3.46 GB 精简体积和校验清单降低了 CI/离线回归评测的拉取与复现成本。

## Verification & Evidence

- **Read Depth**: `deep`
- release notes (`datasets-smerf-v1`, PR #5417): 包含 `alameda`/`berlin`/`london`/`nyc` 共 6,109 张去畸变全分辨率 JPEG 与精简后的 `<capture>/sparse/0/` 真值稀疏模型，总归档体积由 18.46 GB 降至 3.46 GB。
- release notes (`datasets-smerf-v1`): 提供全场景 `smerf` 与基于 `cvg/mpsfm` commit `fa49640862391437865b2fd89ca3db3e6948b63b` 的 `smerf-high`/`medium`/`low`/`minimal` 四档重叠度切分，数据为 CC BY 4.0、切分为 Apache 2.0。
- github_meta & github_readme (`colmap/colmap`, 13,490 stars): COLMAP 软件本体采用 New BSD 协议，并已整合全局 SfM（GLOMAP）与 pycolmap 生态，本次发布为其官方 SfM 基准测试集成资产。
