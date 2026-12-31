---
schema_version: 1
id: "r-20261222-0001"
title: "WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.6
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "sfm-pose-free", "calibration", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.30758"
code_status: "released"
code_url: "https://github.com/Wang-pengfei/WorldMirror-3"
license: "Apache-2.0"
venue: null
arxiv_id: "2612.30758"
arxiv_version: null
aliases: ["arxiv:2612.30758", "url:https://huggingface.co/papers/2612.30758", "github_repo_id:1500893839"]
related_ids: []
sources: ["huggingface_daily@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# WorldMirror 3: Scalable Feed-Forward 3D Reconstruction with Geometry-Aware Sparse Attention

- **ID**: `r-20261222-0001` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.30758
- **Code**: https://github.com/Wang-pengfei/WorldMirror-3 (`released`, license: `Apache-2.0`)

## One-Liner

WorldMirror 3 按几何涌现三阶段分配跨帧注意力（浅层寄存器、中层全局、深层 3D 稀疏），使 patch 注意力随视角数线性增长；SpatialBench 上较 VGGT 大尺度轨迹误差降 41.6%、中尺度深度 AbsRel 降 50.4%，600 帧快 4.5× 且单卡可扩至 2000+ 帧。

## Summary

Tencent Hunyuan、港理工等提出 WorldMirror 3，针对 VGGT 等前馈重建模型全局注意力随视角数二次增长、在大规模场景精度与效率双降的问题。作者探测 24 层网络中间表示发现 3D 几何呈三阶段涌现，据此在浅层使用只交换 camera/register/可选先验特殊 token 的 register attention，中层保留全局注意力建立跨视角对应，深层利用中层预测的相机与深度把 patch token 提升到共享 3D 空间，并以 Hilbert 序列化把邻近 token 分入固定大小窗口执行 geometry-aware sparse attention，使 patch-to-patch 注意力随视角数线性增长。训练端以冻结密集视点教师通过非对称上下文自蒸馏利用无标注网络视频。结果：384×512、256 视角下骨干训练 FLOPs 较稠密全局注意力降 52%、跨帧激活显存降 41%；整模型相对 VGGT 训练 FLOPs 降 53%、显存降 74%。SpatialBench 上中尺度深度 AbsRel 降 50.4%、大尺度轨迹误差降 41.6%、位姿 AUC@30° 提升 17.9%，600 帧推理快 4.5×，单 GPU 可处理 2000+ 帧，覆盖静态/动态场景与零样本 360° 全景。当前未发现开源代码。

## Project Applicability

- **3d-pipeline**: 直接命中前馈多视角重建的序列扩展瓶颈：三阶段注意力分配、基于中间相机/深度预测的 3D 邻域稀疏注意力与 Hilbert 窗口化，可作为 VGGT/MASt3R 类管线向长视频与多视角输入扩展的低成本改造参考；非对称上下文自蒸馏也适合利用无标注手机视频。需关注官方代码是否开源。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML (`2612.30758`): 24 层交替注意力骨干按阶段配置跨帧注意力——浅层 register attention（仅 camera/register/可选内参外参先验等特殊 token）、中层全局注意力、深层 geometry-aware sparse attention。
- arXiv HTML: 深层利用中层预测的相机与深度把 patch token 提升到共享 3D 空间，以 Hilbert 序列化组织固定大小跨视角邻域窗口，使 patch-to-patch 复杂度随视角数线性；384×512、256 视角下训练 FLOPs 降 52%、跨帧激活显存降 41%。
- arXiv HTML: 采用冻结密集视点教师对稀疏输入学生做非对称上下文自蒸馏以利用无标注互联网视频；整模型相对 VGGT 训练 FLOPs 降 53%、GPU 显存降 74%。
- arXiv HTML: SpatialBench 上中尺度深度 AbsRel 降 50.4%、大尺度轨迹误差降 41.6%、位姿 AUC@30° 升 17.9%；600 帧快 4.5×，单 GPU 扩展至 2000+ 帧，并支持动态场景与零样本 360° 全景。

## Updates

- **2026-12-31 [code_released]**: code_released：Wang-pengfei/WorldMirror-3（Apache-2.0，194 stars）为 WorldMirror 3（2612.30758）官方代码，同时开源流式视频版 Delta3R（2612.31363）、两模型 HF 权重、FSDP/CP/SP 训练管线与 42 数据源预处理；README 性能表显著优于 VGGT-Ω（AUC@30° 0.757 vs 0.679，1K 帧 238.7 s vs 583.2 s）。 ([link](https://github.com/Wang-pengfei/WorldMirror-3))
