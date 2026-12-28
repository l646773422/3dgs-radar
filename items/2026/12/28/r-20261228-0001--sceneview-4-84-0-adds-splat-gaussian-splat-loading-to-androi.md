---
schema_version: 1
id: "r-20261228-0001"
title: "SceneView 4.84.0 Adds .splat Gaussian Splat Loading to Android and Web SDK"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://radiancefields.com/sceneview-4-84-0-adds-splat-gaussian-splat-loading"
code_status: "released"
code_url: "https://github.com/sceneview/sceneview/releases/tag/v4.84.0"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/sceneview-4-84-0-adds-splat-gaussian-splat-loading"]
related_ids: []
sources: ["radiancefields.com@2026-12-28"]
first_seen: "2026-12-28T05:37:17Z"
last_seen: "2026-12-28T05:37:17Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# SceneView 4.84.0 Adds .splat Gaussian Splat Loading to Android and Web SDK

- **ID**: `r-20261228-0001` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/sceneview-4-84-0-adds-splat-gaussian-splat-loading
- **Code**: https://github.com/sceneview/sceneview/releases/tag/v4.84.0 (`released`, license: `Apache-2.0`)

## One-Liner

SceneView 4.84.0（Apache-2.0）为 Android（Jetpack Compose + Filament + ARCore）与 Web 3D/AR SDK 新增 .splat 加载，并提供 SplatParser 解码 PLY/SPZ/SPZ v4 与逐 splat 定向椭圆投影。

## Summary

SceneView 是 Apache-2.0 开源 3D/AR SDK（Android 端基于 Jetpack Compose、Google Filament 与 ARCore，定位为 Sceneform 的维护继任者；Web 端 sceneview-web 发布于 npm）。4.22.0（2026-07）起支持高斯泼溅：Kotlin Multiplatform SplatParser 解析 INRIA PLY 与 Niantic SPZ，SplatNode 在 Android 渲染；Web 端 4.23.0 跟进。4.45.0 新增 SPZ v4 并改为按旋转与三轴缩放绘制定向椭圆 splat（Web 4.53.0 对齐）。4.84.0 新增 .splat 格式加载：Android 通过 rememberSplatCloud（3D/AR 场景）或协程 loadSplatCloud(context, fileLocation)，Web 通过 viewer.addSplatNode(url)，底层为 SplatParser.fromSplat 与 SplatParser.parse(bytes, fileName)；空 splat 文件不再崩溃（返回 null 并记录原因，或抛出 SplatParseException）；Kotlin 对 ModelFormat 的穷举 when 需补 SPLAT 分支。同版另含 SceneStage.Studio 展示模式、glTF 分部件点击/改色与实验性 360° 照片场景光照。

## Project Applicability

- **4dgs-spatial-platform**: 可参考其 Android/Web 双端 .splat/.ply/.spz(v4) 解析与逐 splat 定向椭圆投影实现（Filament/Web 渲染路径），作为移动端与浏览器端 3DGS 加载与格式兼容的生态基线；4.84.0 仅静态高斯格式加载，未涉及 4DGS 时间维或流式压缩。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields（2026-12-27）：SceneView v4.84.0 为开源 Android/Web 3D/AR SDK（Apache-2.0，Jetpack Compose + Filament + ARCore，Web 版 sceneview-web 上架 npm）新增 .splat 加载，此前已支持 PLY 与 SPZ。
- 页面：Android 端 rememberSplatCloud / loadSplatCloud(context, fileLocation)，Web 端 viewer.addSplatNode(url)，SplatParser.fromSplat 与 SplatParser.parse(bytes, fileName) 解码原始字节；空文件返回 null 或抛 SplatParseException。
- 页面：自 v4.22.0 起支持 INRIA PLY 与 Niantic SPZ（Kotlin Multiplatform SplatParser），v4.45.0 加入 SPZ v4 与按旋转/轴缩放的定向椭圆投影（Web v4.53.0 对齐）。
- 页面：GitHub sceneview/sceneview releases v4.84.0，Apache-2.0；同版含 SceneStage.Studio、glTF 分部件点击改色与实验性 360° 照片光照。
