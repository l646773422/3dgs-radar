---
schema_version: 1
id: "r-20270102-0002"
title: "colmap/colmap PR #5482: FeatureExtraction: Parallelize image decoding and resizing across worker threads"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "ecosystem-tooling"]
url: "https://github.com/colmap/colmap/pull/5482"
code_status: "released"
code_url: "https://github.com/colmap/colmap/pull/5482"
license: "BSD-3-Clause"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5482", "url:https://github.com/colmap/colmap/pull/5482"]
related_ids: []
sources: ["github_repo:colmap/colmap@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5482: FeatureExtraction: Parallelize image decoding and resizing across worker threads

- **ID**: `r-20270102-0002` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5482
- **Code**: https://github.com/colmap/colmap/pull/5482 (`released`, license: `BSD-3-Clause`)

## One-Liner

COLMAP 已合并 PR #5482 把图像读取/解码/缩放融合进多线程 ImageReaderThread 工作池，有界 in-flight 缓冲（≤16，带 mask 时 ≤8）；Apple Silicon 上 16×4000×3000 JPG→1600 px CPU SIFT 端到端 18.10→12.01 s（1.51×）。

## Summary

COLMAP 已合并 PR #5482 重构特征提取前处理：将 ImageReader 简化为两步接口（线程安全 Read 完成文件 I/O、解码、EXIF 与可选缩略图/掩码加载；Next 按序完成相机/rig 分组与数据库写入），把读取、解码、缩放融合为 FeatureExtractorController 内的单一多线程 ImageReaderThread 池，移除独立 ImageResizerThread 与 resizer_queue。通过成对的有界 JobQueue 与重排映射将 in-flight 读取严格限制在 max_in_flight（≤16，全分辨率掩码时 ≤8），并在 worker 内缩略图后立即释放全分辨率像素缓冲。另集中异常安全停机、消费者对 IsStopped() 采用 drain-and-skip 防背压死锁，并对 image_names 去重。Release -O3 在 Apple Silicon 上 CPU SIFT、16 张 4000×3000 JPG→1600 px、8 线程端到端由 18.10 s 降至 12.01 s（1.51×，峰值 RSS 4.80→5.00 GB）。

## Project Applicability

- **3d-pipeline**: 手机多视角 SfM 预处理可参考其有界并发读取与解码/缩放融合；上游已合并，跟踪发行版升级即可受益。

## Verification & Evidence

- **Read Depth**: `deep`
- 水合 PR 摘要：ImageReader 拆为线程安全 Read 与顺序 Next，ImageReaderThread 融合读取/解码/缩放并移除 ImageResizerThread
- 水合 PR 摘要：in-flight 严格有界 max_in_flight≤16（全分辨率 mask≤8），worker 内 Thumbnail 后立即释放全分辨率像素缓冲；drain-and-skip 防死锁
- 水合 PR 摘要基准：Apple Silicon Release -O3，CPU SIFT 16×4000×3000 JPG→1600 px 8 线程 18.10→12.01 s（1.51×），峰值 RSS 4.80→5.00 GB
- PR 状态查询：colmap/colmap #5482 已 MERGED；PR diff 含 feature_extraction.cc/image_reader.cc 及对应测试
