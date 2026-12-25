---
schema_version: 1
id: "r-20261225-0034"
title: "colmap/colmap PR #5441: Support Python 3.15 in pycolmap wheel builds"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 2.5
target_projects: ["3d-pipeline"]
tags: ["ecosystem-tooling", "calibration"]
url: "https://github.com/colmap/colmap/pull/5441"
code_status: "not_applicable"
code_url: null
license: "NOASSERTION"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:23007417#pr:5441", "url:https://github.com/colmap/colmap/pull/5441"]
related_ids: []
sources: ["github_repo:colmap/colmap@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# colmap/colmap PR #5441: Support Python 3.15 in pycolmap wheel builds

- **ID**: `r-20261225-0034` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/colmap/colmap/pull/5441

## One-Liner

COLMAP PR #5441 为 pycolmap 增加 Python 3.15（cp315）wheel 构建：pyproject 的 cibuildwheel 构建列表加入 15，CI 的 cibuildwheel 4.3.0→4.4.0（捆绑 CPython 3.15.3）。

## Summary

PR #5441 描述：为 pycolmap 增加 Python 3.15（cp315）wheel 打包支持，沿用 #3518（支持 Python 3.14 并淘汰 3.8）的结构。现状：在 CPython 3.15 安装 pycolmap 因找不到兼容 wheel 失败——pycolmap 4.2.1 仅发布 cp310–cp314 wheel 且无源码分发包。修改：`pyproject.toml` 的 `[tool.cibuildwheel].build` 加入 15（cp3{10..15}-{macosx,manylinux,win}*）；`.github/workflows/build-pycolmap.yml` 将 `pypa/cibuildwheel` 从 4.3.0 升到 4.4.0（捆绑 CPython 3.15.3）。验证：pyproject 已固定 pybind11==3.1.0（支持 Python 3.15）；Linux x86_64 与 Windows MSVC 下 Python 3.15 依赖解析通过；`PULL_REQUEST_CIBW_BUILD` 保持不变，常规 CI 仍快，维护者可用 full-ci 标签或手动触发构建含 cp315 的全矩阵。

## Project Applicability

- **3d-pipeline**: 若管线升级到 Python 3.15 并通过 pip 安装 pycolmap（COLMAP 位姿/稀疏重建/SfM 前端常用），该 PR 合并并发布新版本后可避免从源码编译；当前仅 PR，需跟踪合并与发版。

## Verification & Evidence

- **Read Depth**: `metadata`
- PR 描述 (#5441): pycolmap 4.2.1 仅发布 cp310–cp314 wheel 且无源码包，CPython 3.15 安装失败；pyproject 的 `[tool.cibuildwheel].build` 加入 15（cp3{10..15}），CI 的 `pypa/cibuildwheel` 4.3.0→4.4.0（捆绑 CPython 3.15.3）。
- PR 描述: pyproject 已固定 pybind11==3.1.0；Linux x86_64 与 Windows MSVC 下 Python 3.15 依赖解析通过；`PULL_REQUEST_CIBW_BUILD` 不变，常规 CI 保持快，可用 full-ci 标签或手动触发构建 cp315 全矩阵。
