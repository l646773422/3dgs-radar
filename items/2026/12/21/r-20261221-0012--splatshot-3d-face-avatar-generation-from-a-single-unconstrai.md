---
schema_version: 1
id: "r-20261221-0012"
title: "Splatshot: 3D Face Avatar Generation from a Single Unconstrained Photo"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.1
target_projects: ["3d-pipeline"]
tags: ["segmentation-editing", "relighting-appearance"]
url: "https://arxiv.org/abs/2606.01493"
code_status: "released"
code_url: "https://github.com/hliang2/SplatShot"
license: null
venue: null
arxiv_id: "2606.01493"
arxiv_version: 1
aliases: ["arxiv:2606.01493"]
related_ids: []
sources: ["arxiv_rss@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-21T05:39:06Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Splatshot: 3D Face Avatar Generation from a Single Unconstrained Photo

- **ID**: `r-20261221-0012` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2606.01493
- **Code**: https://github.com/hliang2/SplatShot (`released`, license: `unknown`)

## One-Liner

SplatShot 免训练耦合 2D 扩散编辑与 3DGS 拟合，用单张参考图替换已捕获 3D 场景中的人物外观；真实场景参考身份相似度由 0.078 提升至 0.658，代码已开源。

## Summary

SplatShot 针对单张参考图编辑已捕获 3D 场景中人物时的身份保持与跨视角一致性问题，提出免训练框架，在扩散去噪过程中始终耦合 2D 编辑与 3D 拟合：每个去噪步先将人物高斯拟合到预测的干净视角，再用其重渲染的光度反馈引导后续去噪，并用前向噪声感知混合策略结合预测噪声与初始加噪以在早期步提供更干净的 3DGS 监督。同一管线可处理头部与全身替换。作者报告在真实捕获场景上将参考身份相似度从最强基线的 0.078 提升到 0.658，同时显著降低与原身份相似度；在 100 个参考身份的影棚头部捕获上取得最高跨视角身份一致性、最低关键点误差与最佳图像质量。代码位于 https://github.com/hliang2/SplatShot 。注意候选标题为单张照片生成 3D 人脸头像，而摘要实际描述场景内人物替换编辑。

## Project Applicability

- **3d-pipeline**: 其免训练 2D 编辑与 3D 高斯拟合交替反馈思路可供人物/物体替换等后处理参考；偏生成式编辑，不直接解决多视角重建、标定或压缩问题。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要: 免训练框架在每个去噪步将人物高斯拟合到预测干净视角，并以重渲染光度反馈引导去噪；真实场景参考身份相似度 0.078→0.658。
- arXiv 摘要/候选元数据: 代码已发布于 https://github.com/hliang2/SplatShot ；标题指向单张无约束照片的 3D 人脸头像生成，摘要描述场景内人物替换。
