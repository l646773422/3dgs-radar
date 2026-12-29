---
schema_version: 1
id: "r-20261229-0005"
title: "colmap/colmap PR #5426: Add TUM Dynamic dataset to reconstruction benchmark"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "benchmarks-datasets"]
url: "https://github.com/colmap/colmap/pull/5426"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5426"
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5426", "url:https://github.com/colmap/colmap/pull/5426"]
related_ids: ["r-20261222-0012"]
sources: ["github_repo:colmap/colmap@2026-12-29"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2026-12-29T05:45:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5426: Add TUM Dynamic dataset to reconstruction benchmark

- **ID**: `r-20261229-0005` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5426
- **Code**: https://github.com/colmap/colmap/pull/5426 (`released`, license: `NOASSERTION`)

## One-Liner

COLMAP 上游 PR #5426 将 TUM Dynamic 数据集纳入重建基准：Freiburg3 的 sitting/walking 共 8 个序列（CC BY 4.0），切片插值 MoCap 位姿、每 5 帧采样共 1493 张 640×480 图像，打包 8 个 PAX 包 762.3 MiB（原始 4.3 GiB）。

## Summary

COLMAP PR #5426 为重建基准新增 TUM Dynamic（cvg.cit.tum.de 的 Freiburg 3 Dynamic Objects 8 个序列：sitting 与 walking 各 4 段，CC BY 4.0），用于评估强前景运动下的 SfM，配动捕真值位姿。打包为 8 个确定性 PAX tar 包发布于数据集 tag datasets-tum-dynamic-v1（762.3 MiB，原始 4.3 GiB）：保留原始 640×480 RGB（已去畸变 PINHOLE，fx=535.4、fy=539.2、cx=320.1、cy=247.6），丢弃深度图与加速度计日志；groundtruth 的 world_from_camera 位姿按线性平移 + 最短弧四元数 SLERP 插值到 RGB 时间戳（排除 MoCap 范围外或间隔 >0.1 s 帧）；每 5 帧采样（约 6 Hz，每序列 141–252 张、共 1493 张）；内嵌 CC BY 4.0 许可、README、manifest 与逐场景 scene.json/poses.txt；download.py 支持 --datasets tum-dynamic、--categories/--scenes 过滤、SHA-256 校验、安全解包与断点续传。基准配置采用 --data_type video --single_camera 1。本条为 metadata 级核对，未单独 hydrate；对应 2026-12-22 已收录的 colmap/colmap datasets-tum-dynamic-v1 发布条目。

## Project Applicability

- **3d-pipeline**: 与 Bonn Dynamic 互补的动态前景 SfM 基准；CC BY 4.0 许可清晰、体积可控，适合作为动态场景位姿评估备选。

## Verification & Evidence

- **Read Depth**: `metadata`
- 候选片段（colmap/colmap PR #5426）：新增 TUM Dynamic 的 8 个 Freiburg3 序列（sitting/walking 各 4，CC BY 4.0），用动捕真值位姿评估重前景运动下的 SfM。
- 候选片段：保留 640×480 原始 RGB（已去畸变 PINHOLE，fx=535.4/fy=539.2/cx=320.1/cy=247.6），SLERP 插值 world_from_camera 位姿到 RGB 时间戳，每 5 帧采样（141–252 张/序列，共 1493 张）。
- 候选片段：发布 8 个确定性 PAX 包于 datasets-tum-dynamic-v1（762.3 MiB vs 4.3 GiB），内嵌 CC BY 4.0 许可/manifest；PR 描述 --data_type video --single_camera 1。
