---
schema_version: 1
id: "r-20261222-0016"
title: "mote.gs: Open-Source WebGPU Engine Draws Procedural Worlds as Gaussian Splats Without Sorting"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.5
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "rendering-optimization", "ecosystem-tooling"]
url: "https://radiancefields.com/mote-gs-draws-whole-procedural-worlds-as-gaussian-splats"
code_status: "released"
code_url: "https://github.com/3merillon/mote"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/mote-gs-draws-whole-procedural-worlds-as-gaussian-splats"]
related_ids: []
sources: ["radiancefields.com@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# mote.gs: Open-Source WebGPU Engine Draws Procedural Worlds as Gaussian Splats Without Sorting

- **ID**: `r-20261222-0016` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/mote-gs-draws-whole-procedural-worlds-as-gaussian-splats
- **Code**: https://github.com/3merillon/mote (`released`, license: `MIT`)

## One-Liner

开源 WebGPU 引擎 mote.gs（MIT）以密度场在 GPU 上直接生成程序化高斯 splat 世界，不做逐帧排序而用 64 位原子记录最近深度；RTX 3080/Chrome 159 下 2560×1440 约 10 ms，但需 3.8 GB 显存且仅支持桌面 Chrome/Edge 157+。

## Summary

mote.gs 是开发者 3merillon 发布的 MIT 开源 WebGPU 引擎，可从密度场在显卡上直接生成程序化高斯 splat 场景，无需采集或训练。每个 splat 的位置、朝向、颜色与粗糙度在 brick 构建时计算一次；默认场景为半径 6371 km 的地球尺度行星，29 个细节层级从 60,000 km 到 1.4 mm，16×16×16 单元 brick 由父场叠加新细节生成，子 brick 在父 brick 完成后成组打开。计算着色器决定 brick 的构建/绘制/释放，CPU 每帧仅约 60 次 pass。渲染不做排序：每个 splat 将近距与索引写入单个 64 位原子，最近者胜出，并以实体单元隐藏壳遮挡后方与缝隙。逐帧光照含太阳阴影、天空光、地面反弹与大气。RTX 3080 / Chrome 159 实测 2560×1440 约 10 ms，4K 约 18–21 ms，1440 行 + FSR2 类上采样约 11–12.5 ms。需桌面 Chrome/Edge 157+ 与 WebGPU 64 位原子、subgroups、shader-f16；地面存储占 3.8 GB 显存（?room=1 减半），Firefox/Safari/手机尚不支持。

## Project Applicability

- **4dgs-spatial-platform**: mote.gs 的 GPU 端按需 brick 生成与 64 位原子最近深度方案跳过排序，可作为大规模/过程化高斯渲染的 WebGPU 思路参考；但当前依赖桌面级 WebGPU 特性、显存需求高且不支持移动端，与头显 72/90 Hz 与 30k–150k 可见 splat 预算差距大，短期仅作策略参考。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields 报道 (2026-12-19): mote.gs 为 MIT 开源 WebGPU 引擎，从密度场生成程序化高斯 splat（无需采集/训练），默认 Earth 尺度场景分 29 层、16×16×16 cell brick 由父场增量构建，计算着色器驱动构建/绘制/释放。
- 报道: 不排序，每个 splat 将近距与索引写入单个 64 位原子由最近者胜出，并用实体单元隐藏壳遮挡；RTX 3080 / Chrome 159 下 2560×1440 约 10 ms、4K 约 18–21 ms、FSR2 类上采样 1440 行约 11–12.5 ms。
- 报道: 需 Chrome/Edge 157+ 与 WebGPU 64 位原子、subgroups、shader-f16；地面存储占 3.8 GB 显存（?room=1 减半）；Firefox、Safari 与手机暂不支持，源码 github.com/3merillon/mote。
