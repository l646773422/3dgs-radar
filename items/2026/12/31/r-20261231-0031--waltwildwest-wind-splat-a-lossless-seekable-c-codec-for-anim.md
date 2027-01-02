---
schema_version: 1
id: "r-20261231-0031"
title: "waltwildwest/wind-splat: A lossless, seekable C++ codec for animated 3D Gaussian splats. Includes WSP2–6 compression, Godot and Metal readers, and an interactive koi demo."
kind: "repo"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.9
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["4dgs-dynamic", "compression-formats", "ecosystem-tooling"]
url: "https://github.com/waltwildwest/wind-splat"
code_status: "released"
code_url: "https://github.com/waltwildwest/wind-splat"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1516025627", "url:https://github.com/waltwildwest/wind-splat"]
related_ids: []
sources: ["github_radar@2026-12-31", "github_radar@2027-01-01", "github_radar@2027-01-02"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# waltwildwest/wind-splat: A lossless, seekable C++ codec for animated 3D Gaussian splats. Includes WSP2–6 compression, Godot and Metal readers, and an interactive koi demo.

- **ID**: `r-20261231-0031` | **Kind**: `repo` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/waltwildwest/wind-splat
- **Code**: https://github.com/waltwildwest/wind-splat (`released`, license: `MIT`)

## One-Liner

wind-splat 是面向动画 3DGS 的无损可寻址 C++17 编解码器（MIT，实验版 v0.6.0）：WSP2–6 流 + rANS/Zstandard，Showa 样本 39.04→7.81 MB（5.00×；较其 SH0 PLY 17.50×），定位任意帧仅需一个关键帧加至多一个 delta，含 WASM 网页解码器、Godot 与 Metal 读取器。

## Summary

waltwildwest/wind-splat（MIT，23 stars，C++17，实验版 v0.6.0）面向图元数量与足迹随时间变化的动画高斯序列：编码器预测足迹位置、外观及分裂/合并时机，只存修正与复现所需信息；熵编码用 rANS 与 Zstandard。Showa 样本 2,440,249 条高斯记录 48 帧，39.04 MB 原始记录 → 7.81 MB 流（含 seek 索引，5.00×；较其自身 SH0 PLY 导出 17.50×，需注意对照仅限特定布局）；程序化 3D 对 77.56→9.70 MB（7.99×）。加载目录后任意帧只需一个关键帧加至多一个 delta，静止姿态整段仅占一个包。有序记录用字节平面+自适应时空差分，宽记录前 6 个 32 位字可用最高三阶模差分保浮点位；WSP3 支持 16 字节/多尺度 splat 与精细轮廓的相机配准主体（--stride 16 --grid 1920 1080，可选 lattice/motion）；--group 1 为完全独立包；motion search 需显式 --motion；努力级别 1–19。比六种 Zstandard 对照中最小的还少 54.48% 存储，但一个整段归档更小且无 seek 索引。网页 demo 用 WebAssembly 跑 WSP6 解码器，另有 Godot 与可选 Metal 读取器；从视频拟合 splat 记录是独立有损步骤。

## Project Applicability

- **3d-pipeline**: 导出链路可参考其有序记录预测编码（字节平面+时空差分、分组关键帧）与量化旋转无损保护思路；License 为 MIT，便于集成验证。
- **4dgs-spatial-platform**: 直接对应动态 4DGS 流式容器与寻址播放：单文件无损可 seek、静止姿态单包、WASM 解码器都可作自研 4DGS 交付格式参考；实验版、样本规模小，需评估在真实场景序列上的压缩率与解码吞吐。

## Verification & Evidence

- **Read Depth**: `deep`
- README/元数据：waltwildwest/wind-splat，MIT，23 stars，C++17，实验版 v0.6.0；rANS+Zstandard，WSP2–6 流，WASM 网页解码器、Godot 与可选 Metal 读取器
- README：Showa 2,440,249 条记录 48 帧，39.04 MB→7.81 MB（5.00×；较其 SH0 PLY 17.50×，对照仅限特定布局）；程序化 3D 对 77.56→9.70 MB（7.99×），比最小 Zstandard 对照少 54.48%
- README：目录加载后任意帧仅需一个关键帧+至多一个 delta，静止姿态整段一个包；有序字节平面+自适应时空差分，前 6 个 32 位字最高三阶模差分
- README：WSP3 支持 16 字节多尺度 splat+精细轮廓（--stride 16 --grid 1920 1080，lattice/motion），--group 1 独立包，努力级别 1–19；视频拟合为独立有损步骤
