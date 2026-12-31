---
schema_version: 1
id: "r-20261231-0026"
title: "ArthurBrussee/brush PR #591: Clamp negative radicand in decode_quat to prevent NaN"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "abstract"
relevance_score: 2.7
target_projects: ["3d-pipeline"]
tags: ["compression-formats", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/591"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/591"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:591", "url:https://github.com/ArthurBrussee/brush/pull/591"]
related_ids: []
sources: ["github_repo:arthurbrussee/brush@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #591: Clamp negative radicand in decode_quat to prevent NaN

- **ID**: `r-20261231-0026` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/591
- **Code**: https://github.com/ArthurBrussee/brush/pull/591 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #591 修复量化旋转解码 decode_quat 在 a²+b²+c²>1 时返回 NaN（约占 10-bit 三元组 3.55%，含 0x00000000/0xFFFFFFFF），对开方根数取 max(0) 钳制；PR 注明由 AI 代理编写。

## Summary

Brush PR #591：crates/brush-serde 的 decode_quat 在打包 u32 满足 a²+b²+c²>1 时返回 NaN，影响 38,075,840/1,073,741,824（3.55%）个 10-bit 三元组，包括 0x00000000 与 0xFFFFFFFF；在 .sqrt() 前用 .max(0.0) 钳制根数使任意解码有限。PR 正文注明补丁、测试与描述由 AI 代理在作者指导下编写。属压缩数据解码健壮性修复，仅摘要口径。

## Project Applicability

- **3d-pipeline**: 压缩格式解码器的鲁棒性边界案例，可对照自有量化/解包实现检查类似 NaN 输入；依赖 Brush 时受益。

## Verification & Evidence

- **Read Depth**: `abstract`
- 候选 PR 正文：decode_quat 对 a²+b²+c²>1 的 10-bit 三元组（3.55%，含全 0/全 1）返回 NaN，以 .max(0.0) 钳制根数；AI 代理披露
