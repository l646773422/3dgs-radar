---
schema_version: 1
id: "r-20261218-0038"
title: "Surround: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.8
target_projects: ["3d-pipeline"]
tags: ["reconstruction"]
url: "https://arxiv.org/abs/2612.22924"
code_status: "released"
code_url: "https://github.com/facebookresearch/surround"
license: "FAIR Noncommercial Research License"
venue: null
arxiv_id: "2612.22924"
arxiv_version: 1
aliases: ["arxiv:2612.22924", "url:https://huggingface.co/papers/2612.22924", "github_repo_id:1489295500"]
related_ids: []
sources: ["arxiv_api@2026-12-18", "huggingface_daily@2026-12-19", "huggingface_daily@2026-12-20", "huggingface_daily@2026-12-21", "huggingface_daily@2026-12-22"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-22T05:51:24Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Surround: Camera-Controllable 360° Video Generation from Sparse Views via Persistent 3D Conditioning

- **ID**: `r-20261218-0038` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.22924
- **Code**: https://github.com/facebookresearch/surround (`released`, license: `FAIR Noncommercial Research License`)

## One-Liner

Meta 提出基于持久 3D 点云条件的稀疏视角 360° 可控视频生成模型 Surround，可蒸馏至 6.8 FPS 并反哺更优 3DGS 重建。

## Summary

Surround 从任意数量无序透视图出发，以 360° 持久点云渲染作为相机控制条件微调视频扩散模型，解决透视视图移出输入视野后条件丢失的问题，并可蒸馏为最高 6.8 FPS 的少步自回归生成器。生成的全景视频在视角一致性及下游 3DGS 重建效果上优于透视 NVS 方案。

## Project Applicability

- **3d-pipeline**: 在手机极稀疏拍摄视角补全场景（用于填补盲区再做 3DGS 重建）中具备一定参考潜力。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：以 360° 持久点云渲染为条件生成全景视频，蒸馏后达 6.8 FPS 并改善下游 3DGS 重建。

## Updates

- **2026-12-21 [code_released]**: 代码与 4 个预训练检查点已开源（960p/1440p；40 步双向与 4 步自回归），采用 FAIR 非商用研究许可；1440p 81 帧约需 96 GB 显存，配套 MapAnything 点云工具与推理脚本。 ([link](https://github.com/facebookresearch/surround))
