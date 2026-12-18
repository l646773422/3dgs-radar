---
schema_version: 1
id: "r-20261218-0065"
title: "nv-tlabs/3dgrut PR #281: fix(export): handle anti-parallel down vector in estimate_normalizing_transform"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 3.0
target_projects: ["3d-pipeline"]
tags: ["ecosystem-tooling", "calibration"]
url: "https://github.com/nv-tlabs/3dgrut/pull/281"
code_status: "released"
code_url: "https://github.com/nv-tlabs/3dgrut/pull/281"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:951600229#pr:281", "url:https://github.com/nv-tlabs/3dgrut/pull/281"]
related_ids: []
sources: ["github_repo:nv-tlabs/3dgrut@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# nv-tlabs/3dgrut PR #281: fix(export): handle anti-parallel down vector in estimate_normalizing_transform

- **ID**: `r-20261218-0065` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/nv-tlabs/3dgrut/pull/281
- **Code**: https://github.com/nv-tlabs/3dgrut/pull/281 (`released`, license: `Apache-2.0`)

## One-Liner

nv-tlabs/3dgrut PR #281 修复导出归一化变换中反向重力向量（avg_down ≈ -Y）导致场景倒置及 float32 数值精度退化问题。

## Summary

原 `estimate_normalizing_transform` 将 `s < 1e-6` 一律视作已对齐，导致近反平行（倒置）场景直接返回单位矩阵，且原有公式在近 -Y 处存在 float32 抵消误差。PR 改用无除法的 sin/cos Rodrigues 公式保证 O(1) 系数与单位行列式精度，并补齐 12 组单测及 Lean 4 形式化校验。

## Project Applicability

- **3d-pipeline**: 使用 3DGRUT 导出对齐重力朝向的资产时可避免倒置与缩放畸变，同类坐标归一化工具也可借鉴该 Rodrigues 数值写法。

## Verification & Evidence

- **Read Depth**: `abstract`
- PR #281 描述：修复近 -Y 倒置及 float32 抵消误差（det(R) 从 0.9737 提升至 0.999999985），附 12 个单测。
