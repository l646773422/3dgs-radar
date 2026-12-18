---
schema_version: 1
id: "r-20261218-0066"
title: "playcanvas/splat-transform PR #393: fix: Round SOG positions to the nearest 16-bit step"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["compression-formats", "ecosystem-tooling"]
url: "https://github.com/playcanvas/splat-transform/pull/393"
code_status: "released"
code_url: "https://github.com/playcanvas/splat-transform/pull/393"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:905829672#pr:393", "url:https://github.com/playcanvas/splat-transform/pull/393"]
related_ids: []
sources: ["github_repo:playcanvas/splat-transform@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# playcanvas/splat-transform PR #393: fix: Round SOG positions to the nearest 16-bit step

- **ID**: `r-20261218-0066` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/splat-transform/pull/393
- **Code**: https://github.com/playcanvas/splat-transform/pull/393 (`released`, license: `MIT`)

## One-Liner

playcanvas/splat-transform PR #393 修复 SOG 16 位位置编码截断缺陷（改用 Math.round），将位置量化最大误差减半并消除半步系统偏移。

## Summary

SOG 写入器原通过位运算对 0..65535 的浮点位置坐标向下截断，而 splat-transform、PlayCanvas 引擎及 Spark 的 SOG 解码器均未做半步补偿，导致 SOG v2/v3、打包 SOG、HTML 及流式 LOD 输出全部存在最高 1 整步的误差与负向半步系统偏移。该 PR 使用 `Math.round` 对齐四元数与不透明度编码做法，格式完全向后兼容，单测验证最大误差降至 ≤0.51 步。

## Project Applicability

- **3d-pipeline**: 建议尽快升级 splat-transform（或同步自研 SOG 导出器中的位置取整逻辑），免费获得近一倍的 16-bit 位置量化精度提升。
- **4dgs-spatial-platform**: 现有 SOG 解码器无需改动即可兼容新旧文件，新导出的 SOG 资产在近景对齐与接缝处精度更优。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #393 描述：覆盖 SOG v2/v3/bundled/HTML/Streamed LOD，2048 点回归测试最大误差由 1.000 步降至 <=0.51 步。
