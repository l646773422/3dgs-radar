---
schema_version: 1
id: "r-20261221-0005"
title: "artem-kaseka/photo-to-3dgs: Google Antigravity Agent Skill: turn any still photo into a 60 fps Three.js + 3DGS multi-element showcase with 5 lookdev passes, MP4 export, and stereo audio."
kind: "repo"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.3
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/artem-kaseka/photo-to-3dgs"
code_status: "released"
code_url: "https://github.com/artem-kaseka/photo-to-3dgs"
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1502608091", "url:https://github.com/artem-kaseka/photo-to-3dgs"]
related_ids: []
sources: ["github_radar@2026-12-21", "github_radar@2026-12-21", "github_radar@2026-12-22", "github_radar@2026-12-23", "github_radar@2026-12-24", "github_radar@2026-12-25"]
first_seen: "2026-12-21T02:15:39Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# artem-kaseka/photo-to-3dgs: Google Antigravity Agent Skill: turn any still photo into a 60 fps Three.js + 3DGS multi-element showcase with 5 lookdev passes, MP4 export, and stereo audio.

- **ID**: `r-20261221-0005` | **Kind**: `repo` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/artem-kaseka/photo-to-3dgs
- **Code**: https://github.com/artem-kaseka/photo-to-3dgs (`released`, license: `unknown`)

## One-Liner

Google Antigravity 的 photo-to-3dgs Agent Skill 可将单张照片烘焙为 Three.js WebGL2 + 3DGS 多元素展示场景，并自动导出 60fps MP4 与立体声。

## Summary

该仓库是面向 Google Antigravity 的开源 Agent Skill，而非新的 3DGS 重建算法。它先用 Depth Anything V2 Large、Marigold Normals v1.1 与 SAM 2.1 对单张照片做离线烘焙，生成深度、法线、分割等 5 张像素对齐贴图；随后在 Three.js WebGL2 中组合 320×320 地形、约 58k 3DGS 与多层元素着色器，并通过 5 个 lookdev 诊断 pass、无头 Chrome 与 ffmpeg 输出 16 秒 MP4 和 48 kHz 立体声。对 Web 端 3DGS 展示与自动录屏管线有参考价值，但不覆盖多视角重建或真实相机标定。

## Project Applicability

- **4dgs-spatial-platform**: 可参考其 Three.js WebGL2 + 3DGS 层叠渲染、视觉诊断 pass 与无头 Chrome 自动录制流程，用于 4DGS-Spatial-Platform 的演示与内容生产工具链；其几何来自单图深度/法线烘焙，不能替代真实重建。

## Verification & Evidence

- **Read Depth**: `deep`
- README (`artem-kaseka/photo-to-3dgs`): 面向 Google Antigravity 的 Agent Skill，输入单张照片后通过 DAv2 + Marigold + SAM 2.1 离线烘焙 depth/normal/segmentation 等 5 张像素对齐贴图。
- README: 在 Three.js WebGL2 中叠加 320×320 地形、约 58k 3DGS 与多元素着色器，并用无头 Chrome + ffmpeg 导出 16 秒 MP4 与 48 kHz 立体声。
- README: 提供本地脚本安装、`npx skills` 安装与多元素组合示例，但定位为照片驱动的 3DGS 展示短片生成流程而非多视角重建算法。
