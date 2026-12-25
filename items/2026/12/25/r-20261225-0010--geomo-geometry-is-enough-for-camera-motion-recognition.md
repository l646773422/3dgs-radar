---
schema_version: 1
id: "r-20261225-0010"
title: "GeoMo: Geometry Is Enough for Camera-Motion Recognition"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.2
target_projects: ["3d-pipeline"]
tags: ["calibration", "sfm-pose-free"]
url: "https://arxiv.org/abs/2612.41154"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.41154"
arxiv_version: 1
aliases: ["arxiv:2612.41154"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# GeoMo: Geometry Is Enough for Camera-Motion Recognition

- **ID**: `r-20261225-0010` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.41154
- **Code**: `none`

## One-Liner

GeoMo 不用 VLM，而用冻结 3D 模型 DA3 的光流、点轨迹与相机轨迹接一层时序卷积做相机运动识别；四个基准优于 11 个 VLM，ShotBench 87.8、CameraBench 82.7 mAP，参数少 9–22 倍。

## Summary

arXiv:2612.41154v1（cs.CV/cs.CG/cs.CL，2026-12-25）比较相机运动识别的两条路线：SfM/SLAM 类测量（CameraBench 上最佳 MegaSaM 仅 58.2 mAP）与在相机运动问答上微调的 VLM；VLM 仅间接使用 3D 工具，在仅视差不同的渲染对上仍以 34%–41% 概率混淆 pan 与 truck 等相似运动。作者提出 GeoMo：去掉语言模型，测量冻结 3D 模型 DA3 的光流、点轨迹与相机轨迹，再用一个时序卷积读出相机运动类别。相对 11 个 VLM，GeoMo 在四个基准上最佳：ShotBench 相机运动 87.8（比最佳 VLM 高 15.6）、留出 CineTechBench 88.9、CameraBench 82.7 mAP（分别高 13.6 与 29.0），视差孪生混淆率 12.1%，参数量为 VLM 的 1/9–1/22。未见代码链接。

## Project Applicability

- **3d-pipeline**: 若管线需要从视频自动判别相机运动/拍摄方式（用于分场景、筛选输入或元数据），可参考用 DA3 几何量 + 轻量时序头的做法；与标定主链路无直接算法替换关系。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.41154`): GeoMo 去掉语言模型，测量冻结 3D 模型 DA3 的光流、点轨迹与相机轨迹，再用一个时序卷积读出相机运动类别。
- arXiv 摘要: 四个基准优于 11 个 VLM：ShotBench 87.8（+15.6）、CineTechBench 88.9、CameraBench 82.7 mAP（+13.6/+29.0），视差孪生混淆率 12.1%，参数少 9–22 倍。
