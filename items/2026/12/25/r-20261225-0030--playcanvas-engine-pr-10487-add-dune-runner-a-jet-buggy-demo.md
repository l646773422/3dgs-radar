---
schema_version: 1
id: "r-20261225-0030"
title: "playcanvas/engine PR #10487: Add Dune Runner, a jet buggy demo in sunset dunes"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.6
target_projects: ["4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "rendering-optimization"]
url: "https://github.com/playcanvas/engine/pull/10487"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10487", "url:https://github.com/playcanvas/engine/pull/10487"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10487: Add Dune Runner, a jet buggy demo in sunset dunes

- **ID**: `r-20261225-0030` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10487

## One-Liner

PlayCanvas PR #10487 新增 `demos/dune-runner` 演示（软沙四轮车物理、GPU 沙丘单 draw call 至地平线、扬尘/雾/运动模糊等 CameraFrame 效果），引擎未改；demos 分类默认折叠代码面板并在 WebGPU 打开。

## Summary

PR #10487 描述：新增 `demos/dune-runner` 演示——带喷气助推的未来越野车在日落撒哈拉沙丘行驶，引擎本身未改。可复用模块包括：`VehiclePhysics`（任意高度场上的四轮软地面车辆，车轮下陷/打滑/压出车辙并按载荷扬起沙尘）、`DuneField`/`SandTerrain`/`SandTracks`（GPU 生成沙丘、单 draw call 绘制至地平线、近处车辙为真实几何）、`Dust`/`Grains`/`WheelSpray`/`SandWind`、`HazeEffect`/`MotionBlurEffect`（CameraFrame 效果）、`ChaseCamera`/`CarAudio`/`JetFlames`/`DriverInput`/`Autopilot`/`DriveHud`；附带 7.7 MB `dune-runner.glb`（无第三方资产）。示例浏览器中 `demos` 分类现默认折叠代码面板并在 WebGPU 打开（`examples/src/app/category-defaults.mjs`），修复选择 WebGPU 时设备选择器误报 WebGL 2 不支持。

## Project Applicability

- **4dgs-spatial-platform**: 演示本身不涉及 splat，但其单 draw call GPU 地形/尘埃粒子、CameraFrame 后处理组织与 demos 分类默认 WebGPU 的示例配置，可作为大场景 WebGPU 渲染效果与示例入口的参考。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10487): 新增 `demos/dune-runner`（引擎未改），含可复用 `VehiclePhysics`、`DuneField`/`SandTerrain`/`SandTracks`（单 draw call GPU 沙丘至地平线）、`Dust`/`Grains`/`WheelSpray`/`SandWind`、`HazeEffect`/`MotionBlurEffect`、`ChaseCamera` 等模块与 7.7 MB `dune-runner.glb`。
- PR 描述: examples 浏览器 `demos` 分类默认折叠代码面板并在 WebGPU 打开（`examples/src/app/category-defaults.mjs`），修复 WebGPU 默认时设备选择器误报 WebGL 2 不支持。
