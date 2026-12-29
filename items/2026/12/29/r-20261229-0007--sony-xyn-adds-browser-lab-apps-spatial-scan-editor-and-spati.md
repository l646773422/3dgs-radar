---
schema_version: 1
id: "r-20261229-0007"
title: "Sony XYN adds browser Lab apps Spatial Scan Editor and Spatial Virtual Videographer for Gaussian splats"
kind: "release"
status: "watchlist"
status_reason: "ecosystem_release"
read_depth: "metadata"
relevance_score: 3.1
target_projects: ["4dgs-spatial-platform"]
tags: ["web-xr-webgpu", "segmentation-editing", "ecosystem-tooling"]
url: "https://radiancefields.com/sony-xyn-adds-two-browser-lab-apps-for-gaussian-splats"
code_status: "not_applicable"
code_url: null
license: null
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["url:https://radiancefields.com/sony-xyn-adds-two-browser-lab-apps-for-gaussian-splats"]
related_ids: []
sources: ["radiancefields.com@2026-12-29"]
first_seen: "2026-12-29T05:45:04Z"
last_seen: "2026-12-29T05:45:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Sony XYN adds browser Lab apps Spatial Scan Editor and Spatial Virtual Videographer for Gaussian splats

- **ID**: `r-20261229-0007` | **Kind**: `release` | **Status**: `watchlist` (`ecosystem_release`)
- **Link**: https://radiancefields.com/sony-xyn-adds-two-browser-lab-apps-for-gaussian-splats

## One-Liner

Sony XYN 上线两款浏览器端 Lab 应用：Spatial Scan Editor 支持导入 .ply/.splat/.ksplat/.sog/.spz，做地面三点找平、真实尺度设定、对象删除/补洞/复制；Spatial Virtual Videographer 以 AI/手绘/模板相机生成 MP4 视频并导出 USD。

## Summary

Sony 在 XYN Lab 下推出两款实验性浏览器端高斯泼溅应用（需 XYN 账号登录，未公布定价）。(1) Spatial Scan Editor 用于把 splat 场景整理为资产：选地面三点找平、输入真实长度设定真实尺度、选择并删除多余元素、补洞、复制与放置物体；支持 .ply、.splat、.ksplat、.sog、.spz；基于 XYN Spatial Scan 采集数据（Venus FE/Venus H FE 算法，均 beta）可单击选中物体。(2) Spatial Virtual Videographer 将 splat 场景转为视频：相机路径由 AI 生成、手绘或模板选取，支持焦距、图像传感器与景深设置用于预演，导出 MP4 视频与 USD 相机工作。Sony 声明 Lab 应用规格/功能可能变更或停止、不保证运行、不提供个人支持。

## Project Applicability

- **4dgs-spatial-platform**: 体现了浏览器端 splat 编辑/虚拟拍摄的产品形态与格式覆盖（含 .sog/.spz/.ksplat），可作为 Web 端编辑与相机路径/景深预演的参照；但为闭源实验性云应用、需登录且无 API/价格细节，仅作生态与交互参考。

## Verification & Evidence

- **Read Depth**: `metadata`
- Radiance Fields（2026-12-28）：Sony 将 Spatial Scan Editor 与 Spatial Virtual Videographer 加入 XYN Lab apps，均为浏览器端高斯泼溅工具。
- 页面：Spatial Scan Editor 可三点找平、输入真实长度定尺度、删除/补洞/复制对象，读取 .ply、.splat、.ksplat、.sog、.spz；单击选物需 XYN Spatial Scan Venus FE/H FE（beta）生成数据。
- 页面：Spatial Virtual Videographer 支持 AI/手绘路径/模板机位、焦距/传感器/景深设置，导出 MP4 与 USD 相机；两应用需 XYN 账号登录、未列定价，Sony 声明为实验性 Lab 应用且不保证运行、无个人支持。
