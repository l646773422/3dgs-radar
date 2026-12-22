---
schema_version: 1
id: "r-20261218-0037"
title: "GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline"]
tags: ["sfm-pose-free", "reconstruction", "calibration"]
url: "https://arxiv.org/abs/2612.22925"
code_status: "released"
code_url: "https://github.com/szqwu/GenMap"
license: "Apache-2.0"
venue: null
arxiv_id: "2612.22925"
arxiv_version: 1
aliases: ["arxiv:2612.22925", "github_repo_id:1488906766", "url:https://huggingface.co/papers/2612.22925"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# GenMap: Scaling Feed-Forward 3D Reconstruction with Video Generative Priors

- **ID**: `r-20261218-0037` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.22925
- **Code**: https://github.com/szqwu/GenMap (`released`, license: `Apache-2.0`)

## One-Liner

验证视频扩散预训练主干（1.3B–14B）比 DINO 更具 3D 几何扩展性，GenMap 14B 将点图误差较 MapAnything 降低超 30% 并超越 VGGT-Ω。

## Summary

GenMap 将预训练视频扩散 Transformer 与直接几何解码结合，从稀疏无位姿图像单次前向联合预测场景几何、相机位姿、内参与度量尺度。在相同数据与监督下，视频扩散主干随规模增长的精度斜率远超 DINO 初始化的 MapAnything，14B 版本在双视角与四视角基准上超越 VGGT-Ω、Depth Anything 3 与 MapAnything，点图平均误差降低超 30%。

## Project Applicability

- **3d-pipeline**: 揭示下一代无位姿几何基础模型（3DFM）从 DINO 转向视频生成先验的趋势，值得持续跟踪其权重与推理成本。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：14B 视频扩散主干单次前向预测位姿、内参与度量尺度，在 MapAnything 基准点图误差降超 30% 并超越 VGGT-Ω。

## Updates

- **2026-12-22 [code_released]**: GenMap 正式开源推理/训练代码与 genmap_14b 权重（Apache-2.0，LoRA rank 256，2.4 GB），支持 2–4 视角 512×288 单次前向联合输出点图、相机位姿、内参与度量尺度；14B 推理约需 32 GB 显存，1.3B/5B 权重未发布。 ([link](https://github.com/szqwu/GenMap))
