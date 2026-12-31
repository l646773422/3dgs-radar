---
schema_version: 1
id: "r-20261231-0017"
title: "Completion-Aware Compression for Progressive 3D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.0
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["compression-formats", "rendering-optimization"]
url: "https://arxiv.org/abs/2611.32628"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2611.32628"
arxiv_version: 1
aliases: ["arxiv:2611.32628"]
related_ids: []
sources: ["arxiv_rss@2026-12-31"]
first_seen: "2026-12-31T05:47:51Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Completion-Aware Compression for Progressive 3D Gaussian Splatting

- **ID**: `r-20261231-0017` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2611.32628
- **Code**: `none`

## One-Liner

成均馆大学提出 completion-aware 渐进 3DGS 编解码：单一因果流按完整高斯记录增量解码、可在任意接收字节预算细粒度更新，原始 3DGS 压缩 62–88×，同等字节下早期 PSNR 较仅属性分配高 0.48–1.43 dB，50 Mbps 约 0.2 s 可出部分重建。

## Summary

成均馆大学（Reagan Koo、Yeong-Gyu Kim、Eun-Seok Ryu）提出面向渐进交付的 3DGS 编解码器：每个保留高斯编码为单一因果流中的完整记录，解满一条即可渲染，无需等待预定义层边界。流程分两步——场景准备学习高斯保留、SH 阶数（0–3，嵌套门控）、传输顺序与部分场景尺度-不透明度修正（S+O，随接收长度趋于零），并用软门控在多个字节预算下以 Partial/Full 渲染损失加码率正则学习优先级；随后 completion-aware 分配在固定表示上联合优化量化步长与熵上下文，以接收加权率失真目标（含渲染敏感度近似的完成成本）预测记录长度变化对多个截止点及 Full 的影响，最后经因果/算术编码产生一个有序流并支持持续增量解码。受控实验（固定表示、匹配完整文件大小与已接收字节）在三个数据集上早期 PSNR 更高、BD-rate 更低，1/8 PSNR 较仅属性分配提升 0.48–1.43 dB；压缩原始 3DGS 62–88×并保持近参考 Full PSNR；在评测的 50 Mbps 交付模型下约 0.2 s 获得部分重建。项目页 completion-aware.github.io，已读正文未见开源代码链接。

## Project Applicability

- **3d-pipeline**: 导出/压缩环节可借鉴其传输顺序与属性精度的联合分配与部分场景修正，用于生成适配网络分发的渐进容器；需评估与现有 SOG/SPZ 管线的集成方式。
- **4dgs-spatial-platform**: 直接对应流式渐进加载/压缩容器焦点：单一码流支持任意已接收字节下重建并在后续字节到达时增量补全，适合作为 Web/XR 网络流式交付格式设计参考；可关注其 completion-aware 分配与 S+O 部分场景修正，待开源。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 摘要/引言：每条高斯为单一因果流中的完整记录，可在任意接收字节预算下细粒度增量更新并持久解码，无需分层重编码或后续属性精修
- arXiv HTML 摘要：匹配完整文件大小与接收字节下 1/8 PSNR 较仅属性分配高 0.48–1.43 dB；原始 3DGS 压缩 62–88×；50 Mbps 下约 0.2 s 得部分重建
- arXiv HTML 方法：场景准备学习保留/SH 阶数/传输顺序与 S+O 部分场景修正，completion-aware 分配联合优化量化步长与熵上下文，含渲染敏感度完成成本
- arXiv HTML：作者为 Sungkyunkwan University 的 Reagan Koo、Yeong-Gyu Kim、Eun-Seok Ryu；项目页 completion-aware.github.io，已读正文未见代码链接
