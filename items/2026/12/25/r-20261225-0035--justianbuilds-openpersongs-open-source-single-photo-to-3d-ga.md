---
schema_version: 1
id: "r-20261225-0035"
title: "justianbuilds/OpenPersonGS: Open-source single-photo to 3D Gaussian Splatting (3DGS) human avatar & portrait pipeline for a single GPU (RTX 3090/4090/5090). Turn 1 image into a 1.63M-splat 60fps 3D human — includes Codex/Claude skill, QA sweep & offline WebGL viewer."
kind: "repo"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization", "ecosystem-tooling"]
url: "https://github.com/justianbuilds/OpenPersonGS"
code_status: "released"
code_url: "https://github.com/justianbuilds/OpenPersonGS"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1509891167", "url:https://github.com/justianbuilds/OpenPersonGS"]
related_ids: []
sources: ["github_radar@2026-12-25", "github_radar@2026-12-26", "github_radar@2026-12-27", "github_radar@2026-12-28", "github_radar@2026-12-29", "github_radar@2026-12-30", "github_radar@2026-12-31"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# justianbuilds/OpenPersonGS: Open-source single-photo to 3D Gaussian Splatting (3DGS) human avatar & portrait pipeline for a single GPU (RTX 3090/4090/5090). Turn 1 image into a 1.63M-splat 60fps 3D human — includes Codex/Claude skill, QA sweep & offline WebGL viewer.

- **ID**: `r-20261225-0035` | **Kind**: `repo` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/justianbuilds/OpenPersonGS
- **Code**: https://github.com/justianbuilds/OpenPersonGS (`released`, license: `MIT`)

## One-Liner

OpenPersonGS 是 MIT 单图到 3DGS 人像开源流水线（单卡消费级 GPU）：8 阶段渲染-检查闭环含 360° turnaround、开放弧 342° 相机标定、多视角细化与 1,080 视角 QA，输出 1.63M SH2 splats 60fps 与离线单文件 WebGL 查看器。

## Summary

GitHub justianbuilds/OpenPersonGS v0.2.0（MIT，47 stars）是单张人物照片到 3DGS 人像的开源工程流水线，面向单卡消费级 GPU（RTX 3090/4090/5090，16GB 显存 preset）。它把单图重建拆成 8 阶段「渲染-检查」门控闭环：输入像素审计与 SHA-256 锁定、固定相机 360° 自旋转 turnaround（不用 Orbit LoRA）、RGBA 遮罩与开放弧相机标定、几何外壳与下半身非扭曲、几何引导+光流筛选的多视角、分区手术式修复（头发/皮肤/肩带/SH2 高光）、1,080 视角 QA sweep 与单文件离线 WebGL 查看器发布。README 报告单张 941×1672 图在 RTX 3090 上：输出 1,632,489 个 SH2 splats、60fps 自由旋转；相机标定重投影中位 0.975 px，保留 342.03° 旋转弧（17.97° 接缝缺口）；正面 PSNR 24.07 dB、RGB MAE 7.057、手腕伪影探针 0/392、QA 告警 0/1,080；turnaround 由 MiniMax H3 Ref2VA 生成约 14.5 分钟。仓库提供 Codex/Claude/Agent skill 与 CLI 工具链，不自带模型权重（需自备 turnaround 生成器、matte 模型与 gsplat 环境）；查看器基于 @mkkellogg/gaussian-splats-3d + Three.js；v0.2.0 仅静态 3DGS、未支持骨骼/动画与 HDRI 重打光。

## Project Applicability

- **3d-pipeline**: 单图 3DGS 重建的工程门控与 QA 指标（1,080 视角扫描、SHA-256/像素审计、开放弧标定）可借鉴到手机单图/少图重建的验证流程；但依赖外部生成 turnaround 与 matte 模型、仅静态人像，许可 MIT，无模型权重。

## Verification & Evidence

- **Read Depth**: `abstract`
- GitHub README (`justianbuilds/OpenPersonGS` v0.2.0, MIT): 单图到 3DGS 人像流水线，8 阶段渲染-检查闭环（像素审计/SHA-256、360° turnaround、开放弧相机标定、多视角细化、分区修复、1,080 视角 QA、离线 WebGL 查看器）；查看器基于 @mkkellogg/gaussian-splats-3d + Three.js。
- README: RTX 3090 单图输出 1,632,489 个 SH2 splats、60fps；相机标定重投影中位 0.975 px、旋转弧 342.03°；正面 PSNR 24.07 dB、RGB MAE 7.057、QA 告警 0/1,080；turnaround 由 MiniMax H3 Ref2VA 生成约 14.5 分钟。
- README/元数据: 提供 Agent skill 与 CLI，不自带模型权重（需自备 turnaround 生成器、matte 与 gsplat 环境）；v0.2.0 仅静态 3DGS、未支持骨骼动画/HDRI 重打光；GitHub 47 stars、MIT、Python。
