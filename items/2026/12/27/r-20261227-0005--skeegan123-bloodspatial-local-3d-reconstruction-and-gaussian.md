---
schema_version: 1
id: "r-20261227-0005"
title: "Skeegan123/bloodspatial: Local 3D reconstruction and Gaussian splatting in Blood, with native dual-fisheye support, visual SLAM and a macOS viewer."
kind: "repo"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "calibration", "ecosystem-tooling"]
url: "https://github.com/Skeegan123/bloodspatial"
code_status: "released"
code_url: "https://github.com/Skeegan123/bloodspatial"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1511699073", "url:https://github.com/Skeegan123/bloodspatial"]
related_ids: []
sources: ["github_radar@2026-12-27", "github_radar@2026-12-28", "github_radar@2026-12-29", "github_radar@2026-12-30", "github_radar@2026-12-31", "github_radar@2027-01-01"]
first_seen: "2026-12-27T05:39:52Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Skeegan123/bloodspatial: Local 3D reconstruction and Gaussian splatting in Blood, with native dual-fisheye support, visual SLAM and a macOS viewer.

- **ID**: `r-20261227-0005` | **Kind**: `repo` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://github.com/Skeegan123/bloodspatial
- **Code**: https://github.com/Skeegan123/bloodspatial (`released`, license: `MIT`)

## One-Liner

bloodspatial 用 Blood 工具链本地从照片或未拼接 360° 视频重建场景与 3DGS：原生双鱼眼、视觉 SLAM 与 macOS 查看器，M4 Pro 上 5 张照片 0.324 秒解出 5/5 相机，22 分钟 Insta360 X5 视频 11 分 30 秒得 76.7 万点（MIT，实验性）。

## Summary

Skeegan123/bloodspatial（MIT，实验性）是基于 Blood 重建 CLI 的本地 3D 重建与 Gaussian splatting 工作流：支持照片或未拼接 360° 视频，原生支持双鱼眼/Insta360 X5 类素材，内置视觉 SLAM、相机轨迹检查与断隙修复，可在本地训练 splat（docs/bloodsplat.md），附 macOS Studio 查看器，另提供 Windows x86-64 流程。README 给出 Apple M4 Pro 结果：EPFL Fountain 5 张照片 CPU 重建 0.324 秒（5/5 相机、13,425 点，5 次中位数），22 分钟 Insta360 X5 步行视频经 Metal SLAM 耗时 11 分 30 秒（2,811/2,811 选中位置、767,321 点），均不含 splat 训练。Blood CLI 在 Apple silicon 上约 7 MiB，支持从源码构建。仓库明确标注 Experimental，需关注稳定性与文档完整度。

## Project Applicability

- **3d-pipeline**: 双鱼眼 360° 视频直入 + 本地视觉 SLAM + 快速小规模 SfM 贴近 casual 手机/鱼眼采集方向，可作为鱼眼前处理与轻量重建参考；但属 Blood 语言生态、标注 Experimental 且社区很小，暂列观察，待验证精度与可迁移性。

## Verification & Evidence

- **Read Depth**: `abstract`
- GitHub README（Skeegan123/bloodspatial）：从照片或未拼接 360° 视频本地重建，支持原生双鱼眼、视觉 SLAM、相机路径检查、断隙修复与本地 Gaussian splat 训练，附 macOS 查看器。
- README 基准（Apple M4 Pro）：EPFL Fountain 5 张照片 CPU 0.324 秒解出 5/5 相机与 13,425 点（5 次中位数）；22 分钟 Insta360 X5 步行视频 Metal SLAM 11 分 30 秒，2,811/2,811 位置、767,321 点（均不含训练）。
- README：基于 Blood 重建 CLI（约 7 MiB），MIT 许可，仓库自述为 Experimental，提供 Apple silicon 与 x86-64 Linux/Windows 构建流程。
- GitHub 候选元数据：23 stars、Python、MIT，Topics 含 gaussian-splatting、fisheye、slam、structure-from-motion，发布于 2026-12-25。
