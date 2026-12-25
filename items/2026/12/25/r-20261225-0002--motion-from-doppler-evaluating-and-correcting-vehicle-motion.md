---
schema_version: 1
id: "r-20261225-0002"
title: "Motion from Doppler: Evaluating and Correcting Vehicle Motion in Dynamic Gaussian Splatting of Driving Scenes"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["4dgs-dynamic"]
url: "https://arxiv.org/abs/2612.40339"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.40339"
arxiv_version: 1
aliases: ["arxiv:2612.40339"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Motion from Doppler: Evaluating and Correcting Vehicle Motion in Dynamic Gaussian Splatting of Driving Scenes

- **ID**: `r-20261225-0002` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.40339
- **Code**: `none`

## One-Liner

MoDo 在 OmniHD-Scenes 揭示动态高斯重建车辆速度仅为 GT 的 1–17%，用 LiDAR 轨迹与车载雷达 Doppler 融合速度初始化加实例门控 Doppler 损失，把 1–2 s 预测误差减半。

## Summary

arXiv:2612.40339v1（cs.CV，2026-12-25）指出动态高斯泼溅在驾驶场景中可取得高 PSNR 但重建车辆运动严重失真：在 OmniHD-Scenes 上三种近期自监督方法留出帧 PSNR 达 29.9 dB 时，车辆速度仅 1–17% GT；单目相机对视线方向运动不敏感且留出帧位于训练帧间，误差被隐藏。作者提出因果评估（用 3 s 历史预测后 1.9 s），并发现即使由 LiDAR track 初始化的刚性车辆速度，在训练末期也因光度监督变得不可靠。MoDo 用 LiDAR track 与雷达 Doppler 融合初始化速度，并以实例门控 Doppler 损失在训练中约束速度；与同一实例无雷达训练相比，20 个测试场景 1–2 s 预测误差减半，其中约束到 LiDAR track 降约三分之一、Doppler 再降约三分之一。依赖车载雷达/LiDAR 多模态，未见代码链接。

## Project Applicability

- **3d-pipeline**: 依赖车载 LiDAR+毫米波雷达，与手机随意拍摄管线差异大；但其因果运动评估协议与「光度损失会把速度拉偏」的观察，可用于检查动态 3DGS 训练中速度/轨迹监督的退化。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.40339`): 三种自监督动态高斯方法在 OmniHD-Scenes 留出帧 PSNR 达 29.9 dB，但重建车辆仅以 1–17% GT 速度运动；单目相机难观测视线方向运动，留出帧夹在训练帧间掩盖误差。
- arXiv 摘要: MoDo 由 LiDAR track 与雷达 Doppler 融合初始化实例速度并加入实例门控 Doppler 损失；20 个测试场景 1–2 s 预测误差减半（LiDAR 约束约降 1/3，Doppler 再降约 1/3）。
