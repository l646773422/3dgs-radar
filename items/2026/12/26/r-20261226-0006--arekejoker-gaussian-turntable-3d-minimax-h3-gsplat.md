---
schema_version: 1
id: "r-20261226-0006"
title: "Arekejoker/gaussian-turntable: 用一张全身定妆图制作可交互的 3D 高斯肖像。包含 MiniMax H3 环拍、相机标定、gsplat 训练、离线查看器和完整复现文档。"
kind: "repo"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "deep"
relevance_score: 3.6
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "calibration", "ecosystem-tooling"]
url: "https://github.com/Arekejoker/gaussian-turntable"
code_status: "released"
code_url: "https://github.com/Arekejoker/gaussian-turntable"
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1510320907", "url:https://github.com/Arekejoker/gaussian-turntable"]
related_ids: []
sources: ["github_radar@2026-12-26", "github_radar@2026-12-27", "github_radar@2026-12-28", "github_radar@2026-12-29", "github_radar@2026-12-30", "github_radar@2026-12-31"]
first_seen: "2026-12-26T05:38:01Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Arekejoker/gaussian-turntable: 用一张全身定妆图制作可交互的 3D 高斯肖像。包含 MiniMax H3 环拍、相机标定、gsplat 训练、离线查看器和完整复现文档。

- **ID**: `r-20261226-0006` | **Kind**: `repo` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://github.com/Arekejoker/gaussian-turntable
- **Code**: https://github.com/Arekejoker/gaussian-turntable (`released`, license: `unknown`)

## One-Liner

gaussian-turntable 从单张全身图经 MiniMax H3 生成 124 帧环拍、轮廓标定与 gsplat 训练出 465,247 个高斯点的可交互 3D 肖像，附 98 机位流程与离线 Spark 查看器。

## Summary

Arekejoker/gaussian-turntable 是单图生成可交互 3DGS 人物肖像的完整复现工程：Qwen Image 2.1 生成 2048×4096 定妆图，MiniMax H3 以首尾帧约束生成 124 帧环拍；随后通过前景分割、轮廓变化估计非匀速旋转角并以多视角轮廓交集得到初始点云，再从 124 帧中选 48+50=98 个机位训练（gsplat），含全身跟踪、局部配准与纹理精修；最终导出 465,247 高斯点的静态 PLY 与 142.5 MiB 单文件离线 HTML 查看器（Three.js+Spark），并发布 104.7 MiB PLY 与 179.2 MiB 训练数据。留出 8 机位前景轮廓平均 IoU 0.9676，前景内部 RGB MAE 5.28/255，可见眼部区域误差 14.03/255。生成式视角非真实三维测量，仓库未声明开源或商用许可。

## Project Applicability

- **3d-pipeline**: 工程化价值集中在生成式环拍素材的轮廓标定/多机位配准与 gsplat 训练复现，以及把 466k 高斯模型压成单文件离线查看器；但其输入依赖视频生成模型补充侧面/背面而非真实多视角，且未声明开源许可，仅作单图优先与轻量展示参考，不宜直接纳入手机采集重建主链。

## Verification & Evidence

- **Read Depth**: `deep`
- README (`Arekejoker/gaussian-turntable`): 从单张全身定妆图经 MiniMax H3 生成 124 帧固定姿态环拍，选 48+50=98 个机位训练 465,247 个高斯的 3DGS 模型（104.7 MiB PLY）。
- README: 标定阶段分割前景，按轮廓变化估计非匀速旋转角，并以多视角轮廓交集得到初始点云（pipeline/segment.py、angles.py、calibrate.py、hull.py）。
- README: 训练先用 48 个基础机位拟合主体再加入 50 个补充机位，含全身跟踪、局部配准与纹理精修；留出 8 机位前景 IoU 0.9676、内部 RGB MAE 5.28/255。
- README: 交付 Three.js+Spark 打包的单文件离线 HTML 查看器（142.5 MiB）与 gsplat 离线渲染；仓库声明代码/素材/模型未另行授予开源或商用许可。
- GitHub 元数据: 48 stars、8 forks、Python、License 未知、Updated 2026-12-25T02:28:25Z。
