---
schema_version: 1
id: "r-20270101-0011"
title: "ArthurBrussee/brush PR #597: Handle perspective lens distortion that folds inside the image"
kind: "pr"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 3.7
target_projects: ["3d-pipeline"]
tags: ["calibration", "ecosystem-tooling"]
url: "https://github.com/ArthurBrussee/brush/pull/597"
code_status: "released"
code_url: "https://github.com/ArthurBrussee/brush/pull/597"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:762378215#pr:597", "url:https://github.com/ArthurBrussee/brush/pull/597"]
related_ids: ["r-20261231-0021"]
sources: ["github_repo:arthurbrussee/brush@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ArthurBrussee/brush PR #597: Handle perspective lens distortion that folds inside the image

- **ID**: `r-20270101-0011` | **Kind**: `pr` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://github.com/ArthurBrussee/brush/pull/597
- **Code**: https://github.com/ArthurBrussee/brush/pull/597 (`released`, license: `Apache-2.0`)

## One-Liner

Brush PR #597 修复桶形畸变峰值落在图内的透视镜头焦距与幽灵 splat：1920 px、k1=−0.2 时焦距曾从 1000 算成 3.32，且峰值外 splat 未剔除会折回成大片幽灵；统一复用鱼眼折点处理，三个原先不符 COLMAP 的镜头现已匹配。

## Summary

Brush PR #597（基于 #602）：SIMPLE_RADIAL、RADIAL、OPENCV、FULL_OPENCV、RealityCapture、nerfstudio 等带桶形畸变的透视镜头存在与 #581 修复的鱼眼同类问题——当畸变峰值落在图像内时，focal 反解错误（1920 px、k1=−0.2、真实焦距 1000 会算成 3.32），且峰值之外的 splat 未被剔除，会折回图像形成大片幽灵，即使整幅图像本身有效。本 PR 将透视与鱼眼统一到同一折点处理（合并两套 RT8 逆变器，大部分 diff 是把 KB4 辅助函数泛化），并在 Camera 有效性检查中新增 focal 有限性以捕获非有限径向畸变系数。水合 diff 显示 camera_reference 测试移除了三个 KNOWN_BROKEN 镜头的跳过列表（full_opencv/radial/simple_radial_fold_in_image），camera.rs 改动 +129/-116。仓库 Apache-2.0。

## Project Applicability

- **3d-pipeline**: 手机广角/桶形畸变数据的相机模型导入正确性参考：直接对应 COLMAP/nerfstudio 内参解析与峰值外 splat 剔除，建议管线校验同类边界用例。

## Verification & Evidence

- **Read Depth**: `deep`
- 候选 PR 正文：桶形畸变峰值在图内时 1920 px、k1=−0.2、焦距 1000 算成 3.32；峰值外 splat 未剔除会折回成幽灵；统一复用鱼眼折点处理
- 水合 PR diff：camera_reference.rs 移除三个 KNOWN_BROKEN 镜头（full_opencv/radial/simple_radial_fold_in_image）的跳过；camera.rs 改动约 +129/−116
- 水合 diff：Camera 有效性新增 focal(glam::UVec2::ONE).is_finite() 以捕获非有限径向畸变系数；水合仓库元数据 License Apache-2.0
