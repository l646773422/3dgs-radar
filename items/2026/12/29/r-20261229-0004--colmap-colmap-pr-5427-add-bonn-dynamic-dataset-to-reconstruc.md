---
schema_version: 1
id: "r-20261229-0004"
title: "colmap/colmap PR #5427: Add Bonn Dynamic dataset to reconstruction benchmark"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "benchmarks-datasets"]
url: "https://github.com/colmap/colmap/pull/5427"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5427"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5427", "url:https://github.com/colmap/colmap/pull/5427"]
related_ids: ["r-20261222-0013"]
sources: ["github_repo:colmap/colmap@2026-12-29"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2026-12-29T05:45:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5427: Add Bonn Dynamic dataset to reconstruction benchmark

- **ID**: `r-20261229-0004` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5427
- **Code**: https://github.com/colmap/colmap/pull/5427 (`released`, license: `NOASSERTION`)

## One-Liner

COLMAP 上游 PR #5427 将 Bonn Dynamic 数据集纳入重建基准：8 个强前景运动序列、OptiTrack MoCap 真值位姿，最终改为从波恩大学服务器流式拉取 RGB 帧与位姿（避免再分发），发布 8 个确定性 PAX 包（475.5 MiB，对比原始 3.1 GiB）。

## Summary

COLMAP PR #5427 为重建基准新增 Bonn RGB-D Dynamic 数据集（Palazzolo 等，IROS 2019），覆盖 balloon/crowd/moving_nonobstructing_box/person_tracking 各两段共 8 个强前景运动序列，使用 OptiTrack Prime 13 动捕真值位姿。为规避数据再分发许可问题，最终实现中 download.py --datasets bonn-dynamic 通过 RemoteZip 直接从 ipb.uni-bonn.de 流式读取 rgb.txt、groundtruth.txt 与步进采样 RGB PNG，本地套用 marker_to_camera_pose（移除预打包脚本与校验和文件）；共享 TUM 格式样板抽为 _DatasetTUMFormat，bonn_dynamic_manifest.json 记录逐场景深度范围 2.309–2.933 m 与 rotation_accuracy_gt=1.0°，供 --min_parallax_deg 生效；新增 SE(3) 与相对位姿精确测试。PR 描述称发布为 8 个确定性 PAX tar 包（dataset tag datasets-bonn-dynamic-v1，475.5 MiB，对比上游 3.1 GiB），保留原始 640×480 RGB 与官方 ASUS Xtion Pro Live OPENCV 标定。该 PR 对应 2026-12-22 已收录的 colmap/colmap datasets-bonn-dynamic-v1 发布条目。

## Project Applicability

- **3d-pipeline**: 动态前景下的 SfM 鲁棒性基准与数据打包/下载工程参考；若需评估随手拍含行人/移动物体的位姿估计，可作为动态场景测试集候选（注意许可与体积）。

## Verification & Evidence

- **Read Depth**: `deep`
- PR #5427 描述：新增 Bonn Dynamic（8 个标准动态评估序列，OptiTrack Prime 13 动捕真值位姿）到 reconstruction benchmark，评估重前景运动条件下的 SfM。
- PR 描述：为避免无显式再分发许可，download.py --datasets bonn-dynamic 改为从 ipb.uni-bonn.de 通过 RemoteZip 流式读取 rgb.txt/groundtruth.txt 与 stride 采样 RGB，本地应用 marker_to_camera_pose。
- PR 描述：发布 8 个确定性 PAX tar 包于 datasets-bonn-dynamic-v1（475.5 MiB vs 3.1 GiB 上游），保留 640×480 RGB 与官方 OPENCV 标定；manifest 记录逐场景深度 2.309–2.933 m、rotation_accuracy_gt=1.0°。
- PR diff：新增 benchmark/reconstruction/evaluation/bonn_dynamic/README.md（+73）、download.py（+44/-2）、evaluate.py（+9）及对应测试；与既有发布条目 r-20261222-0013 对应。
