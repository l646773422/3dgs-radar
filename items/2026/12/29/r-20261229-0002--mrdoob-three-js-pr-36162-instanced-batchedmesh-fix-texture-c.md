---
schema_version: 1
id: "r-20261229-0002"
title: "mrdoob/three.js PR #36162: Instanced/BatchedMesh: Fix texture clone."
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 2.8
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "ecosystem-tooling"]
url: "https://github.com/mrdoob/three.js/pull/36162"
code_status: "released"
code_url: "https://github.com/mrdoob/three.js/pull/36162"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:576201#pr:36162", "url:https://github.com/mrdoob/three.js/pull/36162"]
related_ids: []
sources: ["github_repo:mrdoob/three.js@2026-12-29"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2026-12-29T05:45:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# mrdoob/three.js PR #36162: Instanced/BatchedMesh: Fix texture clone.

- **ID**: `r-20261229-0002` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/mrdoob/three.js/pull/36162
- **Code**: https://github.com/mrdoob/three.js/pull/36162 (`released`, license: `MIT`)

## One-Liner

three.js PR #36162 修复 InstancedMesh/BatchedMesh 克隆时共享纹理数据的问题：clone() 改为创建独立 TextureSource 并更新 morphTexture 等纹理归属，补 BatchedMesh/InstancedMesh 克隆单测。

## Summary

three.js PR #36162（关联 issue #36127）修复实例化/批处理网格纹理克隆缺陷：两类对象 clone() 时应创建新的纹理源（TextureSource），因为克隆后的批次不再共享纹理数据。此前 morphTexture 等直接复用 source 纹理或共享内部数据，在 WebGPURenderer 下可复现错误共享（PR 附 jsfiddle 复现）。Diff 修改 src/objects/BatchedMesh.js 与 src/objects/InstancedMesh.js，引入 TextureSource 并在 test/unit/src/objects 下新增 BatchedMesh 与 InstancedMesh 的 clone 单测。与高斯泼溅无直接关联，但属于 three.js WebGL/WebGPU 对象克隆正确性修复。

## Project Applicability

- **4dgs-spatial-platform**: 若平台使用 InstancedMesh/BatchedMesh 组织高斯或场景实例并在运行时克隆对象，该修复可避免 WebGPU 下纹理共享导致的错误渲染；属于上游引擎维护，低优先级跟进。

## Verification & Evidence

- **Read Depth**: `deep`
- GitHub PR #36162 描述：Instanced/BatchedMesh 的纹理 clone 损坏，两类对象应各自创建新的TextureSource，克隆批次不能共享纹理数据；附 WebGPURenderer 复现 fiddle。
- PR diff 摘要：src/objects/BatchedMesh.js（+7/-3）与 src/objects/InstancedMesh.js（+14/-1）均引入 TextureSource，移除旧的 morphTexture.clone() 写法。
- PR diff 摘要：新增 test/unit/src/objects/BatchedMesh.tests.js（+35）与 InstancedMesh.tests.js（+47）clone 单元测试；仓库元数据 stars 123262、MIT。
