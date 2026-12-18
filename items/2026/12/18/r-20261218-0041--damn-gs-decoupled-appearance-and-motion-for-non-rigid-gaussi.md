---
schema_version: 1
id: "r-20261218-0041"
title: "DAMN-GS: Decoupled Appearance and Motion for Non-rigid Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.3
target_projects: ["4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "rendering-optimization", "compression-formats", "segmentation-editing"]
url: "https://arxiv.org/abs/2612.22321"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.22321"
arxiv_version: 1
aliases: ["arxiv:2612.22321"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# DAMN-GS: Decoupled Appearance and Motion for Non-rigid Gaussian Splatting

- **ID**: `r-20261218-0041` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.22321
- **Code**: `none`

## One-Liner

提出“可形变矩形父面片 + 嵌套子高斯”层次化 4DGS 表示 DAMN-GS：形变查询减少 13.5x、支持免重训非刚性姿态编辑，并可烘焙为无神经网络的立方 B 样条播放（存储降 2.5x）。

## Summary

现有动态 3DGS（如 Grid4D）为每个高斯逐帧查询形变场，实测形变场计算占 D-NeRF 帧渲染耗时的约 58%，导致外观越精细运动开销越大。DAMN-GS 将运动与外观解耦为层次化 Quad 原语：先用带纹理的矩形父面片（沿用 BBSplat）重建粗几何与运动，再在父面片局部坐标系中初始化大量时间无关的 3D 子高斯并仅渲染子高斯（静态背景用普通 3DGS）。每帧每个父面片仅需一次形变场查询获得刚体位姿，再由 4 个学习角点轨迹构成双线性局部弯折/拉伸，所有子高斯以解析闭式公式跟随运动，新增外观细节完全不增加形变查询与逐高斯时序系数。同一角点形变机制还天然支持免重训的部件重摆姿态编辑。更关键的是，训练后可用最小二乘拟合立方 B 样条替代全局形变网络，实现完全无神经网络（network-free）的推理与时间插值，在 D-NeRF 上形变查询较 Grid4D 少 13.5x、全场景渲染更快且平均 PSNR 更高，B 样条烘焙后运动存储缩小 2.5x（PSNR 仅降 0.36 dB）。

## Project Applicability

- **4dgs-spatial-platform**: 对纯 Web 浏览器/WebXR 播放 4DGS 极具架构价值：摆脱浏览器内运行重型神经形变 MLP 的瓶颈，仅需在顶点着色器或计算着色器里求值少量父 Quad 的立方 B 样条 + 双线性角点插值，即可驱动海量静态子高斯实时运动并支持交互姿态编辑。

## Verification & Evidence

- **Read Depth**: `deep`
- arxiv_html (Sec 1): 实测 Grid4D 在 D-NeRF 上约 58% 的帧渲染时间消耗在逐高斯形变场评估上。
- arxiv_html (Sec 3 & 3.1): Quad 由矩形父面片（单次刚体形变查询 + 4 角点双线性局部形变）与局部坐标下时间无关的子 3DGS 组成，子高斯解析跟随运动。
- arxiv_html (Abstract & Sec 1): D-NeRF 上较 Grid4D 减少 13.5x 形变查询，同高斯数下每个场景渲染更快且平均 PSNR 更高。
- arxiv_html (Sec 1 & 2.4): 训练后以立方 B 样条替换形变场，实现无网络播放与插值，运动存储缩减 2.5x（D-NeRF 平均 PSNR 降 0.36 dB）。
