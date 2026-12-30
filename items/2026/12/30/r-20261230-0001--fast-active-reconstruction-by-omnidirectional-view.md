---
schema_version: 1
id: "r-20261230-0001"
title: "Fast Active Reconstruction by Omnidirectional View"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "deep"
relevance_score: 3.9
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction", "calibration"]
url: "https://arxiv.org/abs/2612.45434"
code_status: "released"
code_url: "https://github.com/Insta360-Research-Team/FAR"
license: "MIT"
venue: "ICLR 2027"
arxiv_id: "2612.45434"
arxiv_version: 1
aliases: ["arxiv:2612.45434"]
related_ids: []
sources: ["arxiv_rss@2026-12-30"]
first_seen: "2026-12-30T05:46:04Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Fast Active Reconstruction by Omnidirectional View

- **ID**: `r-20261230-0001` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.45434
- **Code**: https://github.com/Insta360-Research-Team/FAR (`released`, license: `MIT`)
- **Venue**: ICLR 2027

## One-Liner

FAR 用全景相机做主动重建：Spherical Ray Adapter 把 VGGT-Ω 适配到等距柱状全景并输出流式度量深度与跨窗口一致性，11 个 Macarons++ 场景仅凭 RGB 全景达 83.3% 覆盖率（均程 1017 m），代码/权重/仿真基准已开源。

## Summary

Insta360 Research 等提出 FAR（Fast Active Reconstruction by Omnidirectional View），面向 UAV 载 360° 相机的闭环感知-规划-采集框架。核心：(1) Spherical Ray Adapter (SRA) 将同步位姿注入基于视角的 VGGT-Ω，逐 token 球面光线适配，深度对齐度量尺度并在持久体素图中细化，输出跨窗口一致的流式度量全景深度；(2) Adaptive Initialization 按场景尺度自动配置体素分辨率与视点采样半径。作者同时发布支持实时点云输出与标准规划器接口的仿真平台及 FAR26 基准。11 个 Macarons++ 场景仅用 RGB 全景达 83.3% 覆盖率、平均路径 1017 m，超过使用真值深度的 MAGICIAN（79.4%，1400 m）。README 标注 ICLR 2027，开源代码、推理权重 far_v9.pt、仿真器与 GT 点云；README 徽章为 MIT，GitHub 元数据许可为 NOASSERTION。

## Project Applicability

- **3d-pipeline**: SRA 对 VGGT-Ω 的球面光线适配、流式度量深度与跨窗口一致性机制可借鉴到全景/宽视场输入的前馈重建；完整流程依赖 Linux+Docker+ROS Noetic、CUDA 12.8（建议 24 GB 显存）与 UE 仿真器，直接落地成本较高。

## Verification & Evidence

- **Read Depth**: `deep`
- 摘要与正文：SRA 将同步位姿注入 perspective-based VGGT-Ω，实现流式度量全景深度预测与跨窗口一致性
- 实验：仅 RGB 全景 83.3% 覆盖率、1017 m 平均路径，优于使用真值深度的 MAGICIAN（79.4%，1400 m）
- README：ICLR 2027 accepted；发布代码、Hugging Face 权重 Insta360-Research/FAR_weights 与 FAR_simulator 数据集
- README 要求：Linux+Docker+ROS Noetic、CUDA 12.8（24 GB 显存推荐）、UE5 场景包；GitHub 元数据 License=NOASSERTION，README 徽章为 MIT
