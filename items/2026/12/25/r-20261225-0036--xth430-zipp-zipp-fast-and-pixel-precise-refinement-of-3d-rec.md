---
schema_version: 1
id: "r-20261225-0036"
title: "xth430/zipp: ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions"
kind: "repo"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "abstract"
relevance_score: 4.3
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "calibration", "reconstruction", "benchmarks-datasets", "ecosystem-tooling"]
url: "https://github.com/xth430/zipp"
code_status: "released"
code_url: "https://github.com/xth430/zipp"
license: "MIT (code; zipp.pt CC BY-NC 4.0; VGGT-Ω non-commercial)"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1508344251", "url:https://github.com/xth430/zipp"]
related_ids: ["r-20261224-0006"]
sources: ["github_radar@2026-12-25", "github_radar@2026-12-26", "github_radar@2026-12-27", "github_radar@2026-12-28", "github_radar@2026-12-29", "github_radar@2026-12-30"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# xth430/zipp: ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions

- **ID**: `r-20261225-0036` | **Kind**: `repo` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://github.com/xth430/zipp
- **Code**: https://github.com/xth430/zipp (`released`, license: `MIT (code; zipp.pt CC BY-NC 4.0; VGGT-Ω non-commercial)`)

## One-Liner

ZIPP 用每图一次的小 CNN 将采样点局部对齐到预测投影，再自标定 BA 精化相机/内参/3D 点：ETH3D 上把 VGGT-Ω 的 pose AUC@1° 从 23.3 提到 87.1（--hr，默认 84.0），同一网络无需重训精化 8 个前馈模型与 COLMAP。

## Summary

GitHub xth430/zipp（arXiv:2612.33552；东京大学与 RIKEN，Tianhan Xu、Tatsuya Harada）提出 ZIPP：把前馈 3D 重建精化到像素精度，且耗时小于预测本身。流程：小型 CNN 对每张图只跑一次，将采样点局部对齐到其预测投影周围，再用自标定 bundle adjustment 联合精化相机、内参和 3D 点；支持 VGGT-Ω（默认，4.6 GB 权重需申请）、VGGT-1B/π3 等前馈 backbone 或从已有 COLMAP/NPZ 重建开始。README 报告 ETH3D 上把 VGGT-Ω 的 pose AUC@1° 从 23.3 提升到 87.1（--hr；默认 84.0），同一网络无需重训精化 8 个前馈模型与 COLMAP；输出 COLMAP 模型（sparse/0）与 points.ply 可直接供 3DGS 训练（参考 3DGS/gsplat/PERF-GS 均给出）。支持手机照片（--single-camera）、视频抽帧、rolling shutter（--fps/--frame-step）、opencv 镜头畸变与 --hr 高分辨率模式；示例 11 图 ETH3D 场景中位重投影误差 2.45 px→0.13 px。需 Linux、NVIDIA Ampere+ GPU、驱动 570+/CUDA 12.8、Python 3.11/3.12，推荐 24 GB 显存（可 --ff-chunk 32 降显存）；训练单 GPU 74 分钟。代码 MIT，zipp.pt checkpoint 为 CC BY-NC 4.0，VGGT-Ω 非商用研究许可。

## Project Applicability

- **3d-pipeline**: 直击 SfM/标定/BA 前端：可作为 VGGT-Ω/VGGT-1B/COLMAP 输出的即插即用像素级精化层，直接产出 3DGS 可读 COLMAP 模型，AUC@1° 23.3→87.1 收益显著且比预测更快；注意 Linux+NVIDIA Ampere+/24GB 推荐、VGGT-Ω 权重需申请、checkpoint 非商用，需在手机视频/随意拍摄场景实测。

## Verification & Evidence

- **Read Depth**: `abstract`
- GitHub README (`xth430/zipp`, arXiv:2612.33552): 每图一次小 CNN 将采样点局部对齐到预测投影，随后自标定 BA 精化相机/内参/3D 点；ETH3D 上把 VGGT-Ω 的 pose AUC@1° 从 23.3 提到 87.1（`--hr`；默认 84.0），同一网络无需重训精化 8 个前馈模型与 COLMAP。
- README: 输出 COLMAP 模型（`sparse/0`）与 `points.ply` 供 3DGS 训练直接读取；支持 VGGT-Ω/VGGT-1B/π3 或已有 COLMAP 初始化，支持手机 `--single-camera`、视频抽帧、`--rolling-shutter` 与 opencv 畸变；示例 11 图中位重投影误差 2.45 px→0.13 px。
- README/仓库: 需 Linux、NVIDIA Ampere+ GPU、驱动 570+/CUDA 12.8、Python 3.11/3.12，建议 24 GB 显存（可 `--ff-chunk 32`）；代码 MIT、`zipp.pt` 为 CC BY-NC 4.0、VGGT-Ω 非商用研究许可；GitHub 19 stars、Python。
