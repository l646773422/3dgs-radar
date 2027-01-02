---
schema_version: 1
id: "r-20261229-0006"
title: "harryzhangzhx/FlashSfM: Structure from motion in CUDA: photos to camera poses in a fraction of a second, and to trained 3D Gaussians in about one second"
kind: "repo"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.2
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction"]
url: "https://github.com/harryzhangzhx/FlashSfM"
code_status: "released"
code_url: "https://github.com/harryzhangzhx/FlashSfM"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1512061345", "url:https://github.com/harryzhangzhx/FlashSfM"]
related_ids: ["r-20261221-0009"]
sources: ["github_radar@2026-12-29", "github_radar@2026-12-30", "github_radar@2026-12-31", "github_radar@2027-01-01", "github_radar@2027-01-02"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# harryzhangzhx/FlashSfM: Structure from motion in CUDA: photos to camera poses in a fraction of a second, and to trained 3D Gaussians in about one second

- **ID**: `r-20261229-0006` | **Kind**: `repo` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://github.com/harryzhangzhx/FlashSfM
- **Code**: https://github.com/harryzhangzhx/FlashSfM (`released`, license: `Apache-2.0`)

## One-Liner

FlashSfM（Apache-2.0）用完整 CUDA SfM 流水线（SIFT、匹配、5 点 RANSAC、旋转平均、位置估计、BA）加 InstantGS 同进程训练，在 RTX 4090 上 fastest 0.95 秒 / fine 1.81 秒从照片得到 3DGS；位姿精度接近 GLOMAP 但快约三个数量级。

## Summary

FlashSfM（UBC/Columbia，Hao Xuan Zhang、Zhengbo Zou）是完整结构光运动流水线：SIFT 特征、图像对选择、匹配、5 点 RANSAC、旋转平均、位置估计与光束法平差全部在 CUDA 中实现，外层为薄 PyTorch 封装，无学习组件且不依赖 COLMAP；InstantGS 作为子模块同进程训练高斯，无需中间文件，结果保存为 .ply 与 COLMAP 格式相机。README 基准（RTX 4090、Ryzen 7 5800X、进程内预热后均值）：Mip-NeRF 360 / Tanks and Temples / Deep Blending 13 场景照片到高斯，fastest 相机 0.36 s + 训练 0.59 s = 0.95 s（PSNR 26.87 / SSIM 0.827 / LPIPS 0.233），fine 0.59 s + 1.22 s = 1.81 s（27.41 / 0.844 / 0.210），对比 GLOMAP + InstantGS 349 s、VGGT-μ refined + InstantGS 59.5 s。位姿 AUC@1°/5°（内参未知）：Mip-NeRF 360 fastest 88.8/97.7（0.42 s）、fine 90.9/98.1（0.63 s），GLOMAP 94.4/98.9（331 s）；TnT fastest 83.4/94.6（0.65 s）；ETH3D fastest 80.3/92.7（0.26 s）。局限：需 Linux、NVIDIA RTX 30 系及以上（仅测试 4090 24 GB）、驱动 575+、约 20 GB 磁盘，未提供 Windows 支持；重复性建筑（Courthouse/Palace）结果不稳定，重叠少的少图可能丢相机，超过约 1500 张图建议 fine。作者自述并非处处最准（GLOMAP 在 1° 更精确）。仓库 22 stars、Apache-2.0，附 paper.pdf 与 Zenodo DOI。

## Project Applicability

- **3d-pipeline**: 与一次性前馈位姿（VGGT/MASt3R）不同，这是可复现的多视图几何 SfM + InstantGS 融合方案：无 COLMAP、无中间文件、全过程极快，且位姿精度在 TnT/ETH3D 上优于 FastMap/InstantSfM、接近 GLOMAP，直接命中 3d-pipeline 的重建与校准方向。需注意当前仅支持 Linux + RTX 30/40 系、代码很新（22 stars）且重复纹理建筑与低重叠输入有已知失败模式；建议先复现 README 基准再评估迁移与 Windows/消费级 GPU 适配。

## Verification & Evidence

- **Read Depth**: `deep`
- GitHub README：FlashSfM 是纯 CUDA 结构光运动流水线（SIFT、对选择、匹配、5 点 RANSAC、旋转平均、位置估计、BA）+ 薄 PyTorch 层，无学习组件、无需 COLMAP；InstantGS 作为子模块同进程训练高斯，输出 .ply 与 COLMAP 相机。
- README 表格（RTX 4090，13 场景均值）：fastest 相机 0.36 s + 训练 0.59 s = 0.95 s，PSNR 26.87/SSIM 0.827/LPIPS 0.233；fine 0.59 s + 1.22 s = 1.81 s，PSNR 27.41/SSIM 0.844/LPIPS 0.210；GLOMAP+InstantGS 349 s、VGGT-μ refined+InstantGS 59.5 s。
- README 位姿表：AUC@1°/5° Mip-NeRF 360 fastest 88.8/97.7（0.42 s）、fine 90.9/98.1（0.63 s），GLOMAP 94.4/98.9（331 s）；TnT fastest 83.4/94.6（0.65 s）、ETH3D fastest 80.3/92.7（0.26 s）；作者明确指出重复建筑与低重叠少图等弱项。
- README 安装要求：Linux、NVIDIA RTX 30 系或更新（仅测试 RTX 4090 24 GB）、驱动 575+、约 20 GB 磁盘；支持 undistorted 照片与视频输入，可 opt_k 估计内参与径向畸变，导出 COLMAP 格式。
- 仓库元数据：harryzhangzhx/FlashSfM，Apache-2.0，22 stars / 1 fork，Python，含 paper.pdf 与 Zenodo DOI 10.5281/zenodo.25646203。
