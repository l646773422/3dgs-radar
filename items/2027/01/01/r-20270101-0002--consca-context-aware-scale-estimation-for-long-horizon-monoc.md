---
schema_version: 1
id: "r-20270101-0002"
title: "ConsCa: Context-Aware Scale Estimation for Long-Horizon Monocular 3D Reconstruction"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.2
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free", "reconstruction"]
url: "https://arxiv.org/abs/2612.49943"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.49943"
arxiv_version: 1
aliases: ["arxiv:2612.49943"]
related_ids: []
sources: ["arxiv_rss@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ConsCa: Context-Aware Scale Estimation for Long-Horizon Monocular 3D Reconstruction

- **ID**: `r-20270101-0002` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.49943
- **Code**: `none`

## One-Liner

PKU 的 ConsCa 用 Pi3X 重叠窗口深度比与 Metric3D v2 稀疏度量深度做递归卡尔曼尺度锚定，把平移幅值约束注入局部 BA 而不做全局轨迹优化；KITTI/VBR/Kimera-Multi 平均 ATE 最低（VBR 较次优降 30.9%），四个稠密重建基准 F1 最高，无需训练。

## Summary

北京大学提出 ConsCa：面向公里级长时单目视频的尺度一致重建，无需额外训练。基于 DROID-W 稠密 BA，将关键帧组成重叠参考窗口并用多视图 3DFM（Pi3X）推理得到窗口内深度与相机位姿。Contextual Scale Fusion 递归估计各窗口相对首窗口的对数尺度 ℓk：用相邻窗口共享帧同像素深度比的中位数 dk 作为相对尺度观测（取双窗 3DFM 置信度高于各自图像中位数的像素），再用 Metric3D v2 度量深度求 gk 与固定桥 c=exp(−g0) 得到锚定首窗口尺度的观测 zk=log c+gk，以随重叠度自适应的时序先验做卡尔曼融合，避免链式累积。随后由窗口尺度对齐 3DFM 几何，利用预测相机中心推导平移幅值约束，结合 RoMa 匹配精化的相对旋转，在局部 BA 中联合优化位姿与深度，避免全局轨迹优化；再将合并尺度对齐的 3DFM 深度与 SLAM 深度用于稠密点云重建。摘要报告在 KITTI、VBR、Kimera-Multi 等长轨迹（>1 km）上平均 ATE RMSE 最低，VBR 较次优降 30.9%，四个稠密重建基准 F1 最高。水合文本覆盖摘要、引言、相关工作和 3.1–3.2 方法，实验节被截断；已读部分未见代码链接。

## Project Applicability

- **3d-pipeline**: 长时手机视频尺度漂移的直接解法：Pi3X 窗口深度比 + Metric3D v2 锚点 + 局部 BA 平移幅值约束，可模块化接入现有前馈/SfM 管线；需多窗口推理与度量深度模型，实时性未知，代码未确认开源。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 摘要：递归融合重叠窗口同像素深度比与绑定共同尺度参考的稀疏度量深度，适配时序先验并平衡局部一致与持久锚定
- arXiv HTML 3.1–3.2 方法：构建在 DROID-W 上，3DFM 先验来自 Pi3X，Metric3D v2 度量深度经桥 c=exp(−g0) 形成 zk=log c+gk，重叠深度比 dk 取共享帧中位对数比，卡尔曼融合得 ℓk
- arXiv HTML 摘要/引言：由窗口尺度推导平移幅值约束并结合 RoMa 精化相对旋转注入局部 BA，不做全局轨迹优化；KITTI/VBR/Kimera-Multi 平均 ATE 最低，VBR 较次优降 30.9%，四个稠密重建基准 F1 最高
- arXiv HTML 方法：合并尺度对齐的 3DFM 与 SLAM 深度输出稠密点云；无需额外训练；水合正文未见代码链接
