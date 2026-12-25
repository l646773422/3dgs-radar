---
schema_version: 1
id: "r-20261225-0038"
title: "three.js r188 Adds Antialiased Mode for Gaussian Splats and Chunked SPZ v4 Decoding"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.9
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization", "compression-formats", "ecosystem-tooling"]
url: "https://radiancefields.com/threejs-r188-adds-an-antialiased-gaussian-splat-mode"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/threejs-r188-adds-an-antialiased-gaussian-splat-mode"]
related_ids: []
sources: ["radiancefields.com@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# three.js r188 Adds Antialiased Mode for Gaussian Splats and Chunked SPZ v4 Decoding

- **ID**: `r-20261225-0038` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/threejs-r188-adds-an-antialiased-gaussian-splat-mode

## One-Liner

three.js r188 为原生 GaussianSplat 增加 antialiased 与 filterSize 选项（适配 Mip-Splatting 训练 splats，SPZLoader 读取 SPZ header 标志），并把 SPZ v4 解码改为 8 MB 分块流式 ZSTD，绕过 2 GB WASM 堆上限并以 dispose() 防止内存攀升。

## Summary

Radiance Fields（2026-12-23）：three.js r188 为其原生 GaussianSplat 渲染器增加抗锯齿模式与 filterSize 构造选项，面向用 Mip-Splatting 训练的 splats。r186–r187 对所有 splat 固定使用 0.3 的 2D 滤波器并缩放不透明度补偿；r188 改为 antialiased 与 filterSize 两选项：antialiased 开启时滤波器降到 0.1 并保留不透明度补偿，关闭时回到 0.3 且不缩放不透明度，也可传入自定义 filterSize 匹配其它训练 kernel。SPZLoader 会从 SPZ header 读取 antialiased 标志传给渲染器（无标志的 SPZ 用 0.3 且不补偿）；PLY 等其它格式没有该字段，加载器默认 antialiased，迁移指南提醒两选项须与 splat 训练方式一致。SPZLoader 另改变 SPZ v4 解压：此前大流虽不报错但数据损坏，因 ZSTD 解码器 WebAssembly 堆无法超过 2 GB（40M splats、3 阶球谐的单流约需 2.7 GB），r188 用 streaming zstddec 构建按 8 MB 分块解码，截断或尺寸错误流会抛错，ZSTD window >128 MB 的帧被拒绝。GaussianSplat 与 CountingSort 增加 dispose() 以在示例切换 splats 时阻止内存攀升。r188 已在 npm 发布（MIT）。

## Project Applicability

- **4dgs-spatial-platform**: 直接相关：若平台用 three.js 原生 GaussianSplat/SPZLoader，r188 的 antialiased/filterSize 需与训练 kernel（Mip-Splatting 与否）匹配才能正确渲染；SPZ v4 8 MB 分块流式解码解决大 splat 流（>2 GB 堆需求）数据损坏，dispose() 修复切换场景时内存上升。此前 r188 release 仅以标题收录被略过，此条补充具体技术细节。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields (Dec 23, 2026): three.js r188 的 GaussianSplat 新增 `antialiased`（开启 filter 0.1+不透明度补偿；关闭 0.3 不缩放）与 `filterSize` 构造选项，适配 Mip-Splatting 训练 splats；SPZLoader 从 SPZ header 读取 antialiased 标志，PLY 等默认 antialiased。
- 报道: SPZLoader 以 streaming zstddec 按 8 MB 分块解码 SPZ v4 流，规避 2 GB WebAssembly 堆上限导致的静默损坏（40M splats 3 阶 SH 约需 2.7 GB）；截断/尺寸错误流抛错，ZSTD window >128 MB 被拒。
- 报道: GaussianSplat 与 CountingSort 新增 `dispose()` 阻止切换时内存攀升；示例新增 Splat Lab 参考场景；r188 已在 npm 以 MIT 发布。
