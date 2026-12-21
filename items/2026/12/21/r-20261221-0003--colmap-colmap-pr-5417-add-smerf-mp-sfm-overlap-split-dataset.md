---
schema_version: 1
id: "r-20261221-0003"
title: "colmap/colmap PR #5417: Add SMERF MP-SfM overlap split datasets to reconstruction benchmark"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["benchmarks-datasets", "sfm-pose-free", "calibration", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5417"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5417"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5417", "url:https://github.com/colmap/colmap/pull/5417"]
related_ids: ["r-20261220-0002"]
sources: ["github_repo:colmap/colmap@2026-12-21"]
first_seen: "2026-12-21T02:15:39Z"
last_seen: "2026-12-21T02:15:39Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5417: Add SMERF MP-SfM overlap split datasets to reconstruction benchmark

- **ID**: `r-20261221-0003` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5417
- **Code**: https://github.com/colmap/colmap/pull/5417 (`released`, license: `NOASSERTION`)

## One-Liner

COLMAP PR #5417 将 SMERF MP-SfM 四档重叠度切分接入 reconstruction benchmark，为低重叠度 SfM 评测补充四场景基准与打包/测试实现。

## Summary

该 PR 为 COLMAP reconstruction benchmark 新增 SMERF 数据集支持，包含 `smerf-high`/`medium`/`low`/`minimal` 四档 MP-SfM 重叠切分，并接入下载、评测与打包脚本。打包流程只保留 `alameda`/`berlin`/`london`/`nyc` 四个 Zip-NeRF/SMERF 去畸变场景的全分辨率 JPEG 与稀疏真值模型，剥离未三角化 2D 关键点，生成带校验清单的确定性归档；同时修复场景级 covisibility 阈值传递并补充测试。与已登记的 `datasets-smerf-v1` 发布条目为同一工作，本条聚焦 PR 实现细节。

## Project Applicability

- **3d-pipeline**: 可用于在低重叠度视图条件下复现和回归评测 `3d-pipeline` 的相机标定、增量/全局 SfM 与前馈重建；具体数据与归档用法可参考关联发布条目 `datasets-smerf-v1`。

## Verification & Evidence

- **Read Depth**: `deep`
- PR diff (`benchmark/reconstruction/evaluation/smerf/__init__.py`): 新增 DatasetSMERFHigh/Medium/Low/Minimal 与 manifest/checksums 加载，按 MP-SfM 划分过滤重建观测并设置逐场景 covisibility 阈值。
- PR diff (`evaluation/smerf/package_smerf.py`): 仅取 alameda/berlin/london/nyc 的全分辨率 images/ 与 sparse/0，剥离未三角化 2D 关键点，生成确定性 PAX tar 归档与校验清单。
- PR diff (`benchmark/reconstruction/download.py`, `evaluate.py`): 将 SMERF 四档数据集接入现有 COLMAP reconstruction benchmark 下载与评测入口，并补充 pytest 覆盖。
