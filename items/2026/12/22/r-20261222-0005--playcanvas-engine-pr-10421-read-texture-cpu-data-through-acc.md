---
schema_version: 1
id: "r-20261222-0005"
title: "playcanvas/engine PR #10421: Read texture CPU data through accessors outside Texture"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.2
target_projects: ["4dgs-spatial-platform"]
tags: ["ecosystem-tooling", "compression-formats", "web-xr-webgpu"]
url: "https://github.com/playcanvas/engine/pull/10421"
code_status: "not_applicable"
code_url: null
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:19696006#pr:10421", "url:https://github.com/playcanvas/engine/pull/10421"]
related_ids: []
sources: ["github_repo:playcanvas/engine@2026-12-22"]
first_seen: "2026-12-22T05:51:24Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# playcanvas/engine PR #10421: Read texture CPU data through accessors outside Texture

- **ID**: `r-20261222-0005` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/playcanvas/engine/pull/10421

## One-Liner

PlayCanvas V3 纹理数据 API 第 1b 步：引擎代码不再直接读写 Texture 内部 `_levels`，SOG 解压像素改存自有字段，XR 感测深度改用 `Texture#write` 并以 R32F 对应类型数组上传。

## Summary

PlayCanvas engine PR #10421 将纹理 CPU 数据访问统一迁移到新增的 `cpuLevelCount`/`getCpuLevel` 内部访问器，为下一步替换 Texture 内部存储模型铺路，PR 声明公共 API 不变。与高斯生态最相关的是 SOG 解压路径：`src/scene/gsplat/gsplat-sog-data.js` 改为把 GPU 读回的像素保存在自身字段，不再写入 Texture._levels；XR 视图在 CPU 上写入感测深度时改用 `Texture#write` 并按深度格式选择 typed array，修复 R32F 深度此前从 Uint8Array 上传的问题。DDS、glTF 克隆、立方体贴图等解析器同步迁移，相关单元测试更新。

## Project Applicability

- **4dgs-spatial-platform**: PlayCanvas 是 Web 端 3DGS 与 SuperSplat 的渲染基础；该 PR 直接触及 SOG 解压像素存储与 WebXR 深度纹理上传路径，跟踪纹理 API 演进有助于提前适配 SOG 加载与头显 passthrough 深度合成。

## Verification & Evidence

- **Read Depth**: `deep`
- PR #10421 描述与 diff: `src/scene/gsplat/gsplat-sog-data.js` 的 GSplatSogIterator 不再从 `Texture._levels[0]` 读数据，改为从自有字段读取并由 getCpuLevel 提供访问。
- PR diff: `src/framework/xr/xr-view.js` 引入 getPixelFormatArrayType 与 TextureUtils，PR 说明 CPU 感测的 XR 深度改用 `Texture#write`，此前 R32F 深度错误地以 Uint8Array 上传。
- PR diff: `src/platform/graphics/texture.js` 新增 `cpuLevelCount` 与 `getCpuLevel` 访问器；cubemap、glb、dds、dds-prefiltered、webgl-graphics-device 等改为通过访问器读写 CPU 层级。
- PR 说明: 属于 V3 纹理数据 API（#10119）step 1b，公共 API 不变；`test/scene/gsplat-sog-v3.test.mjs` 等测试同步修改。
