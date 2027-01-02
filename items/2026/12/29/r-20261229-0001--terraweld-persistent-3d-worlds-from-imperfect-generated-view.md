---
schema_version: 1
id: "r-20261229-0001"
title: "TerraWeld: Persistent 3D Worlds from Imperfect Generated Views"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "deep"
relevance_score: 3.3
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.42213"
code_status: "none"
code_url: "https://github.com/Z-L-D/comfyui-zld"
license: "Apache-2.0"
venue: null
arxiv_id: "2612.42213"
arxiv_version: null
aliases: ["arxiv:2612.42213", "url:https://huggingface.co/papers/2612.42213", "github_repo_id:1164744280"]
related_ids: []
sources: ["huggingface_daily@2026-12-29"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# TerraWeld: Persistent 3D Worlds from Imperfect Generated Views

- **ID**: `r-20261229-0001` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.42213
- **Code**: https://github.com/Z-L-D/comfyui-zld (`none`, license: `Apache-2.0`)

## One-Liner

TerraWeld 从稀疏生成全景重建持久 3DGS：以 RoMa v2 对应做分块深度对齐（TerraAlign）搭建几何骨架，前馈高斯预测器 TerraInit 初始化，再用参考条件扩散 TerraFix 逐位置 3D Spot-Welding 修复纹理；50 场景上视觉质量与美学分数更高、跟踪/光流循环误差更低。

## Summary

TerraWeld（四川大学、腾讯等）面向 3D 世界生成，将稀疏生成全景图重建为可持久复用的 3D 高斯场景。流程分三部分：TerraAlign 用 RoMa v2 稠密匹配在固定相机位姿下联合优化分块尺度和偏移，修正前馈模型 WorldMirror 2.0 预测的相机 Z 深度，建立跨视角一致几何骨架；TerraInit 基于 SplatAnything 架构与 2DGS 思路，把高斯尺度/朝向锚定到预测深度与内参给出的表面足迹，并在训练时使用预测深度缩小训练-推理差距；TerraFix 为单步参考条件扩散 Transformer，配合 3D Spot-Welding 在采样位置渲染多个方向视图、修复后作为监督反复更新高斯，生成视图仅作修复参考。摘要报告 50 个场景上平均视觉质量与美学分数更高，平均跟踪误差与光流循环误差低于对比重建基线；消融支持深度对齐与学习初始化作用，目标复用减少修复调用。仅见项目页，未发现代码发布。

## Project Applicability

- **3d-pipeline**: 分块深度对齐（尺度/偏移参数化 + 局部刚性正则）可借鉴到 VGGT/前馈深度在多视角上的几何一致化，TerraInit 的表面足迹锚定初始化也贴合 3DGS 训练初始化；但核心场景是生成全景而非真实随手拍，且依赖扩散修复，暂作方法参考，不达必读门槛。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 2612.42213：TerraAlign 对每个视图划分 G×G patch，学习每块尺度 s 与偏移 b，在逆深度空间修正相机 Z 深度，并用三维一致性损失 + 正则联合优化所有视图（RoMa v2 匹配、固定相机位姿）。
- arXiv HTML 2612.42213：TerraInit 基于 SplatAnything 前馈高斯架构与 2DGS 思路，以深度与内参计算每像素表面足迹锚定高斯尺度/朝向；训练用冻结 WorldMirror 2.0 预测深度而非真值深度。
- arXiv HTML 2612.42213：TerraFix 为单步参考条件扩散 Transformer，3D Spot-Welding 在每个采样位置渲染多方向视图并多次更新高斯，用修复渲染作唯一图像监督；摘要称 50 场景上视觉质量/美学分数更高、跟踪与光流循环误差更低。
- arXiv abs 页面：项目页 https://ealicesora.github.io/TerraWeld/，正文未见代码仓库链接，候选检测 detected_github_urls 为空。

## Updates

- **2027-01-02 [code_released]**: code_released 事件命中 Z-L-D/comfyui-zld（Apache-2.0，36 stars，152 代码文件），但水合 README/元数据确认其为通用 ComfyUI 节点集合（视频/图像生成引导、采样器等），未提及 TerraWeld 或 arXiv 2612.42213，非官方代码；本条维持 code_status=none、watchlist 3.3，TerraWeld 仍待官方代码发布。 ([link](https://github.com/Z-L-D/comfyui-zld))
