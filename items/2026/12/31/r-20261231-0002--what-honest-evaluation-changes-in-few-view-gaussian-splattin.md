---
schema_version: 1
id: "r-20261231-0002"
title: "What Honest Evaluation Changes in Few-View Gaussian Splatting: Poses, Protocols and Geometry"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.3
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "benchmarks-datasets"]
url: "https://arxiv.org/abs/2612.47553"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.47553"
arxiv_version: 1
aliases: ["arxiv:2612.47553"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# What Honest Evaluation Changes in Few-View Gaussian Splatting: Poses, Protocols and Geometry

- **ID**: `r-20261231-0002` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.47553
- **Code**: `none`

## One-Liner

《What Honest Evaluation Changes in Few-View Gaussian Splatting》用 4,244 次运行证明少视角 NVS 用全图 COLMAP 位姿会隐藏代价：仅用训练图位姿时 VGGT/DA3/MASt3R 的 PSNR 损失随视角数增至 48 视角 3.07 dB，标准测试位姿精修掩盖大部分差距。

## Summary

UMass Amherst 的 Kunal Chavan 对少视角新视角合成评测协议做受控研究：在 LLFF、Mip-NeRF 360、DTU 上共 4,244 次训练运行，分离位姿来源、初始点云与测试时位姿精修三个因素。结论：(1) 使用仅由训练图估计的前馈位姿（VGGT、Depth Anything 3、MASt3R）时，代价随视角数增长而位姿误差不增——3 视角约 0，9 视角 LLFF 0.93 dB、DTU 1.84 dB，48 视角 Mip-NeRF 360 3.07 dB；DTU Chamfer 0.25→0.50 mm；30 个场景中 28 个成立，对普通 3DGS 与 FSGS 均成立。(2) 这是前馈估计器特性而非诚实位姿通病：训练图 COLMAP 在所有视图注册时最多 0.6 dB（0.12–0.59 dB），但在 Mip-NeRF 360 仅 1–2/7 场景能全注册。(3) 标准协议隐藏大部分代价：去掉测试位姿精修后代价增至 2.2–3.7 倍（≥6 视角），稀疏 SfM 初始化让诚实位姿在 3 视角反而领先 1.29 dB，在半张测试图上精修打分则显示部分收益来自图像拟合；精修训练位姿可挽回约 2/3 代价（DTU 上 PSNR 全挽回但几何未挽回）。论文不提出新方法，给出六条报告建议并称发布代码、划分与全部逐次运行结果（已读正文未见链接）。

## Project Applicability

- **3d-pipeline**: 直接关系手机少视角/无位姿重建的真实评测：建议按其“仅训练图位姿、初值匹配、测试精修开关、半图留出审计”协议重跑现有前馈管线；“精修训练位姿挽回约 2/3 代价”可作标定后处理参考。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 摘要/引言：4,244 次训练运行覆盖 LLFF/Mip-NeRF 360/DTU，分离位姿来源、初始点云与测试时位姿精修
- arXiv HTML 摘要：训练图前馈位姿的 PSNR 代价从 3 视角约 0 增至 9 视角 LLFF 0.93 dB、9 视角 DTU 1.84 dB、48 视角 Mip-NeRF 360 3.07 dB；DTU Chamfer 0.25→0.50 mm
- arXiv HTML 引言：去掉测试位姿精修后代价大 2.2–3.7 倍（≥6 视角）；稀疏 SfM 初始化的 3 视角使诚实位姿反优 1.29 dB；精修训练位姿挽回约 2/3
- arXiv HTML 摘要/协议节：训练图 COLMAP 仅在 1–2/7 Mip-NeRF 360 场景全注册；论文称发布代码、划分与逐次运行结果，已读正文未见代码链接
