---
schema_version: 1
id: "r-20261231-0003"
title: "Patronus: Lighting as Geometric Supervision for 3D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.2
target_projects: ["3d-pipeline"]
tags: ["filtering-denoising", "reconstruction", "relighting-appearance"]
url: "https://arxiv.org/abs/2612.47729"
code_status: "released"
code_url: "https://github.com/liuyifan22/shadow"
license: null
venue: null
arxiv_id: "2612.47729"
arxiv_version: 1
aliases: ["arxiv:2612.47729"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Patronus: Lighting as Geometric Supervision for 3D Gaussian Splatting

- **ID**: `r-20261231-0003` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.47729
- **Code**: https://github.com/liuyifan22/shadow (`released`, license: `unknown`)

## One-Liner

斯坦福 Patronus 提出阴影一致性损失：用 DINOv3 预测的阴影图与光源位置约束 3DGS，在 20 视角 6 个室内基准上把浮尘质量平均减半、深度误差降 21%，PSNR 基本不变，可即插即用到既有 3DGS 与去浮尘方法。

## Summary

Stanford 的 Yifan Liu 提出 Patronus：基于“有光无影处不应有遮挡物”的直观物理，把光照作为 3DGS 几何监督。给定每视角阴影图与光源位置，用高斯现有不透明度渲染从表面点到光源的透射率与阴影图，对图像判定为受光的像素施加单侧损失 max(0, Ŝ−S̃) 压低挡光高斯的不透明度，阴影像素不参与以免造出虚假遮挡物；加入自阴影偏移，并基于 gsplat 的 6 面立方体不透明度切片阴影图实现。真实图像未标注阴影/光源，作者训练 DINOv3 ViT-B/16 加像素解码器与 6 查询光源解码器（1–6 个点/面光源），仅用 ProcTHOR 10K 房屋的 411K SAPIEN 光线追踪渲染训练，未知房间阴影 F1 0.69–0.75，再跨视角三角化固定光源。3 个模拟与 3 个真实室内基准、20 训练视角、32 个场景：浮尘质量平均减半、深度误差平均降 21%、各基准 PSNR 变化在 0.5 dB 内；作为即插项叠加到不透明度正则、专用去浮尘与少视角方法上再减 35% 浮尘，并在 2/3 场景降低 DN-Splatter 浮尘。代码 github.com/liuyifan22/shadow。

## Project Applicability

- **3d-pipeline**: 面向手机拍摄的 3DGS 训练期几何约束与后处理：阴影一致性损失不依赖深度/法线先验，可与现有浮尘过滤和少视角正则叠加；光照假设与预测器失败场景需实测，仓库内容尚未深读。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 摘要/方法：单侧阴影一致性损失只用高斯不透明度，惩罚受光像素到光源路径上挡光的高斯；基于 gsplat 的立方体不透明度切片阴影图实现，可接入任意 3DGS 优化
- arXiv HTML 摘要/引言：预测器为 DINOv3 ViT-B/16 加像素/光源解码器，仅在 ProcTHOR 10K 房屋 411K 光线追踪渲染上训练，未知房间阴影 F1 0.69–0.75，跨视角三角化出光源
- arXiv HTML 摘要：3 模拟 + 3 真实室内基准 20 训练视角、32 场景，浮尘质量平均减半、深度误差平均降 21%，PSNR 在 0.5 dB 内；叠加既有方法再减 35% 浮尘
- 论文正文给出代码地址 https://github.com/liuyifan22/shadow（候选元数据同）；未深读仓库
