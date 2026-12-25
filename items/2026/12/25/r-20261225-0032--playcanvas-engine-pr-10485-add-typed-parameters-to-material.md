---
schema_version: 1
id: "r-20261225-0032"
title: "playcanvas/engine PR #10485: Add typed parameters to Material#setParameter"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.0
target_projects: ["4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "rendering-optimization", "web-xr-webgpu"]
url: "https://github.com/playcanvas/engine/pull/10485"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10485", "url:https://github.com/playcanvas/engine/pull/10485"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10485: Add typed parameters to Material#setParameter

- **ID**: `r-20261225-0032` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10485

## One-Liner

PlayCanvas PR #10485 为 `Material#setParameter` 增加可选类型参数：带类型的参数存入材质 uniform buffer/bind group 并只在变更时上传，无需每次 draw 重发 GPU；WebGL2 无 bind group 时纹理仍按旧方式。

## Summary

PR #10485 描述：`Material#setParameter` 接受可选 type。带类型的参数与其属性一起存入材质的 uniform buffer 或 bind group，不再每次 draw 发送 GPU：带类型值在下次渲染前仅在变化时上传一次，无需调用 `Material#update`；带类型纹理会占材质 bind group 槽位（WebGL2 无 bind group，纹理仍按旧方式设置）。类型会被记住，后续调用只需传值；不带类型时行为与之前一致。MeshInstance 可按名称覆盖带类型参数（无需类型）。适用于 `ShaderMaterial`、`LitMaterial`、`StandardMaterial`（自定义 shader chunks 可用）；`StandardMaterial`/`LitMaterial` 的 `ambientSH` 与 `LitMaterial` 传给 shader 的设置已改为 typed（Addresses #9407）。Debug 构建会报告与 shader 声明不匹配的类型。首次设置类型、改变类型、调整数组大小或删除带类型参数会重建材质 shader，建议在首次渲染前设好类型。

## Project Applicability

- **4dgs-spatial-platform**: 若平台用 PlayCanvas 自定义 splat/后处理 shader 并通过 `setParameter` 每帧传参，可改用 typed uniform/bind group 降低逐 draw 开销；注意类型需在首次渲染前设好，改变类型会触发 shader 重建。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#10485): `Material#setParameter(name, value, type)` 带类型参数存入材质 uniform buffer 或 bind group，仅变更时在下次渲染前上传一次（无需 `Material#update`）；WebGL2 无 bind group，纹理仍按旧方式设置。
- PR 描述: 类型被记住，不带类型行为不变；MeshInstance 可按名覆盖；适用于 ShaderMaterial/LitMaterial/StandardMaterial，`ambientSH` 与 LitMaterial 设置已改为 typed（Addresses #9407）；首设/改类型/改数组大小/删除会重建 shader。
