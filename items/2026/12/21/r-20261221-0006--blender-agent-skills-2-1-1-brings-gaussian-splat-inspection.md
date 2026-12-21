---
schema_version: 1
id: "r-20261221-0006"
title: "Blender Agent Skills 2.1.1 Brings Gaussian Splat Inspection"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["ecosystem-tooling", "compression-formats", "filtering-denoising"]
url: "https://radiancefields.com/blender-agent-skills-lets-coding-agents-inspect-splats"
code_status: "released"
code_url: "https://github.com/EL4CTEO/blender-skills"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/blender-agent-skills-lets-coding-agents-inspect-splats"]
related_ids: []
sources: ["radiancefields.com@2026-12-21"]
first_seen: "2026-12-21T02:15:39Z"
last_seen: "2026-12-21T02:15:39Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Blender Agent Skills 2.1.1 Brings Gaussian Splat Inspection

- **ID**: `r-20261221-0006` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/blender-agent-skills-lets-coding-agents-inspect-splats
- **Code**: https://github.com/EL4CTEO/blender-skills (`released`, license: `MIT`)

## One-Liner

开源 Blender Agent Skills 2.1.1 新增 3DGS 技能，可让编码代理在 Blender 5.3 中检查、导入并按透明度/尺度/包围盒过滤 PLY 与 SPZ 高斯点云。

## Summary

Blender Agent Skills 2.1.1 是一个 MIT 许可的开源 Blender 5.3 工作流包，包含 28 个技能与 45 个工具，支持 Claude Code、Codex、Gemini CLI、Copilot 与 Cursor。其 3DGS 技能可对 PLY/SPZ 做轻量头部扫描（Blender 5.2 LTS/5.3 可用），在 Blender 5.3 原生导入后报告局部坐标包围盒，并提供 `--min-opacity`、`--max-scale`、`--bounds` 过滤与隐藏快照；同时检查非有限属性、非正尺度、零长度四元数与越界透明度。对 `3d-pipeline` 的资产验收、坏点检查与批处理脚本化有参考价值。

## Project Applicability

- **3d-pipeline**: 可借鉴其 PLY/SPZ 头部校验、透明度/尺度/包围盒过滤及多视角检查工作流，用于 `3d-pipeline` 出口资产的自动化 QA 与后处理脚本；当前主要面向 Blender 桌面环境，不直接运行于 Web 管线。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 报道: Blender Agent Skills 2.1.1 的 3DGS 技能支持 PLY/SPZ 头部扫描与 Blender 5.3 原生导入，并提供 `--min-opacity`、`--max-scale`、`--bounds` 过滤。
- 报道: 项目采用 MIT 协议，仓库为 github.com/EL4CTEO/blender-skills，包含 28 个技能和 45 个工具，安装方式包括 npm 包与插件市场。
