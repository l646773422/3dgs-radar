---
schema_version: 1
id: "r-20261224-0006"
title: "DMap: Efficient Dense Matching and Bundle Adjustment for Accurate 3D Reconstruction"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.6
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "calibration", "reconstruction", "benchmarks-datasets", "ecosystem-tooling"]
url: "https://arxiv.org/abs/2612.35478"
code_status: "released"
code_url: "https://github.com/cvg/dmap"
license: "Apache-2.0 (code; model weights non-commercial)"
venue: "ICLR 2027"
arxiv_id: "2612.35478"
arxiv_version: null
aliases: ["arxiv:2612.35478", "url:https://huggingface.co/papers/2612.35478"]
related_ids: []
sources: ["huggingface_daily@2026-12-24"]
first_seen: "2026-12-24T05:40:21Z"
last_seen: "2026-12-24T05:40:21Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# DMap: Efficient Dense Matching and Bundle Adjustment for Accurate 3D Reconstruction

- **ID**: `r-20261224-0006` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.35478
- **Code**: https://github.com/cvg/dmap (`released`, license: `Apache-2.0 (code; model weights non-commercial)`)
- **Venue**: ICLR 2027

## One-Liner

ICLR 2027 DMap：用冻结多视图主干特征做稠密匹配并在规则像素网格上 GPU 稠密 BA，直接输出相机位姿/内参与深度（Apache-2.0 已开源）。

## Summary

DMap（ETH Zurich、Google、Microsoft Spatial AI Lab；ICLR 2027）指出直接回归的深度 3D 模型存在信息瓶颈、丢弃亚像素几何约束，而经典优化虽达亚像素精度却难以扩展到稠密对应且依赖启发式离散 track。方法先以 LoopMap、Pi4 或 VGGT-Omega 等冻结前馈模型一遍给出初始相机与深度，再从同一模型潜在特征解码视图对间稠密匹配（均摊单视图表示计算，逐对只需轻量粗匹配与局部卷积细化），最后以规则视图图上的规则 2D 像素网格替代不规则点 track 做稠密 BA，将数百万深度变量在毫秒级并行边缘化；输出 COLMAP 模型（sparse/0）、融合点云、逐图深度与位姿。在 ETH3D、Texture-Poor、TUM RGB-D、ETH3D-SLAM 等无序/序列基准取得 SOTA，ETH3D 相对位姿 AUC@1° 达 88.6%。需 Linux + NVIDIA GPU、Python 3.12+、CUDA 版 PyTorch 2.13+、Triton 3.7+；代码 Apache-2.0，模型权重为非商业许可。

## Project Applicability

- **3d-pipeline**: 可直接作为 SfM/标定与 BA 精化的对照基线：输入手机照片或视频（手机照片建议 `--camera-model SIMPLE_RADIAL`），输出标准 COLMAP 模型/深度/位姿，可评估接入现有 3DGS 训练前置流程；注意权重非商业许可与 CUDA/GPU 依赖。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 摘要 (`2612.35478`): 从冻结多视图主干潜在特征提取稠密多视对应；以规则视图图上的规则 2D 像素网格代替不规则点 track，深度变量并行边缘化；ETH3D 相对位姿 AUC@1° 88.6%。
- GitHub README (`cvg/dmap`): ICLR 2027；`dmap reconstruct photos/ --model loopmap|pi4|vggt-omega` 输出 COLMAP 模型 `sparse/0`、`points.ply`、逐图 `depth/`、`poses.npz` 与 `config.yaml`；代码 Apache-2.0，权重非商业。
- GitHub README: 需 Linux、NVIDIA GPU、Python 3.12+、CUDA 版 PyTorch 2.13+、Triton 3.7+；手机/相机照片建议 `--camera-model SIMPLE_RADIAL`；长视频与大场景用 `examples/large_scene.yaml`。
- GitHub 元数据: 80 stars / 4 forks / Python / Apache-2.0，最近更新 2026-12-23；README 提供 Hugging Face 权重与 demo，支持照片文件夹与视频（`--fps` 采样）输入。
