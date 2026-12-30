---
schema_version: 1
id: "r-20261230-0002"
title: "SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["segmentation-editing", "reconstruction"]
url: "https://arxiv.org/abs/2612.45777"
code_status: "released"
code_url: "https://github.com/zhenzhongcao/SurfInst-GS"
license: null
venue: null
arxiv_id: "2612.45777"
arxiv_version: 1
aliases: ["arxiv:2612.45777"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SurfInst-GS: Surface-Aligned Contrastive Instance Gaussian Splatting SLAM with Lightweight Semantic Purification and Multi-Plane Editing

- **ID**: `r-20261230-0002` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.45777
- **Code**: https://github.com/zhenzhongcao/SurfInst-GS (`released`, license: `unknown`)

## One-Liner

SurfInst-GS 是解耦式 RGB-D 3DGS SLAM：在线 ~30 FPS 建图结合表面平坦正则与 12 维对比实例场，离线 4.07 s 无需 MLLM 提纯实例语义，并支持 2–3 s 多平面 3DGS 修补编辑。

## Summary

摘要显示该方法针对开放词表 3DGS SLAM 的语言特征内存开销与跨边界渗漏问题：在线建图把最小轴表面平坦正则、紧致 12-d 单位球对比实例场与语义梯度高斯分裂结合，再接 0.33 s 闭式可见性提升；离线仅 4.07 s、无需 MLLM，通过 Top-3 SigLIP2 裁剪、双空间 Z-score 融合、亲和合并与 3D 连通分量双边 CRF 提纯对象语义；最后用正交 1–3 支撑平面分解实现 2–3 s 交互式多平面 3DGS inpainting。Replica 上 37.37 dB PSNR、0.3219 Global-102 mIoU、55.13% 单查询 mAcc（约 30× 更快建图下综合第一）、96.57% 孔洞 alpha 填充。代码链接 github.com/zhenzhongcao/SurfInst-GS 来自候选元数据，未深读 README。

## Project Applicability

- **3d-pipeline**: 开放词表实例级 3DGS 分割与平面修补可作后处理/编辑能力参考；RGB-D 输入与 SLAM 在线假设与纯手机视频管线不同，需评估迁移成本。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选摘要：RGB-D 3DGS SLAM，在线 ~30 FPS，0.33 s 闭式可见性提升，离线 4.07 s 无 MLLM 语义提纯
- 候选摘要：Replica 37.37 dB PSNR、0.3219 Global-102 mIoU、55.13% single-query mAcc、96.57% hole alpha fill
- 候选元数据：detected GitHub URL https://github.com/zhenzhongcao/SurfInst-GS；仅摘要口径，未 hydrate
