---
schema_version: 1
id: "r-20261222-0014"
title: "priest735/AffineGS: [NeurIPS 2026] AffineGS: Unlocking Accurate Geometry in 3DGS via Spatially Varying Affine Rectification"
kind: "repo"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "deep"
relevance_score: 3.8
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "calibration", "filtering-denoising"]
url: "https://github.com/priest735/AffineGS"
code_status: "released"
code_url: "https://github.com/priest735/AffineGS"
license: "Apache-2.0"
venue: "NeurIPS 2026"
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1497776855", "url:https://github.com/priest735/AffineGS"]
related_ids: []
sources: ["github_radar@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# priest735/AffineGS: [NeurIPS 2026] AffineGS: Unlocking Accurate Geometry in 3DGS via Spatially Varying Affine Rectification

- **ID**: `r-20261222-0014` | **Kind**: `repo` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://github.com/priest735/AffineGS
- **Code**: https://github.com/priest735/AffineGS (`released`, license: `Apache-2.0`)
- **Venue**: NeurIPS 2026

## One-Liner

NeurIPS 2026 AffineGS 开源实现（Apache-2.0）：在 DN-Splatter/nerfstudio 上引入空间变化仿射校正与 Depth-Anything-V2 单目深度先验，提升稀疏视角与室内扫描的 3DGS 几何/网格精度。

## Summary

AffineGS 是 NeurIPS 2026 论文（arXiv:2611.07709）的官方开源实现，构建在 DN-Splatter、Nerfstudio 与 gsplat 之上，仓库采用 Apache-2.0。方法使用 Depth-Anything-V2（ViT-L）生成单目视差，并以 OpenCV contrib 导向滤波平滑空间变化的仿射场，配合深度/法线/梯度几何损失指导 3DGS 优化。README 提供 NeRF-LLFF 稀疏视角（2–5 视角、10 seeds）、MuSHRoom（iPhone/Kinect 6 场景，30k 迭代，约 1.5–2 小时/场景）与 ScanNet++ 的完整训练评测流程及期望结果，环境为 Ubuntu + RTX 3090 + PyTorch 2.1.2/CUDA 12.1，安装 nerfstudio 1.1.3 与 gsplat 1.0.0。注意 Depth-Anything-V2-Large 权重为 CC-BY-NC-4.0 非商用许可。

## Project Applicability

- **3d-pipeline**: 面向 3DGS 几何精度与稀疏视角/室内扫描质量，可作为引入单目深度先验与空间变化仿射校正的候选基线；但 Depth-Anything-V2 权重为非商用许可，且需替换为可商用深度模型后才适合产品化。

## Verification & Evidence

- **Read Depth**: `deep`
- README (`priest735/AffineGS`): NeurIPS 2026 论文官方实现，基于 DN-Splatter 与 Nerfstudio，仓库 License Apache-2.0，44 stars、1 fork（Updated 2026-12-15）。
- README: 使用 Depth-Anything-V2 (ViT-L) 生成单目视差（权重 1.3 GB，CC-BY-NC-4.0），并以 OpenCV contrib 导向滤波（cv2.ximgproc.guidedFilter）平滑空间变化仿射场、指导 3DGS 几何。
- README: 提供 NeRF-LLFF 稀疏视角（2–5 视角、10 seeds）、MuSHRoom（iPhone 采集 6 场景、30k 迭代、每场景约 1.5–2 小时）和 ScanNet++ 的复现脚本与期望结果。
- README: 环境为 Ubuntu、RTX 3090、Python 3.8、PyTorch 2.1.2、CUDA 12.1，安装 nerfstudio 1.1.3 与 gsplat 1.0.0；完整 MuSHRoom 数据约需 31 GB 解压空间。
