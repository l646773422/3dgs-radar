---
schema_version: 1
id: "r-20261225-0024"
title: "Mitigating SM-Level Load Imbalance in 3D Gaussian Splatting on GPUs"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.5
target_projects: ["4dgs-spatial-platform"]
tags: ["rendering-optimization"]
url: "https://arxiv.org/abs/2611.12319"
code_status: "released"
code_url: "https://github.com/junharyu/lachesis"
license: "Apache-2.0"
venue: null
arxiv_id: "2611.12319"
arxiv_version: 2
aliases: ["arxiv:2611.12319", "github_repo_id:1509472205"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-30T05:46:04Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Mitigating SM-Level Load Imbalance in 3D Gaussian Splatting on GPUs

- **ID**: `r-20261225-0024` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2611.12319
- **Code**: https://github.com/junharyu/lachesis (`released`, license: `Apache-2.0`)

## One-Liner

该文指出 GPU 3DGS 渲染的 SM 级负载不均（屏幕 tile 工作量悬殊）造成长执行尾，用持久 kernel 先调度重 tile 并跨 CTA 切分离群 tile，alpha blending 在城市场景平均加速最高 2.93x、最不均帧 5.6x，无需重训或专用硬件。

## Summary

arXiv:2611.12319（cs.DC/cs.CV/cs.GR/cs.LG；本次 replace-cross 公告）识别 GPU 3DGS 渲染的根本低效：屏幕 tile 工作量不均导致严重 SM 级负载不均与长执行尾，大部分 SM 空闲而少数在处理计算密集 tile，在大规模城市场景尤甚。作者提出软件定义 GPU 调度：持久 kernel 先调度重 tile，并将离群 tile 选择性切分到多个 CTA；轻量逐帧策略利用渲染管线已有 tile 统计决定何时切分与切多少。无需重训或专用硬件，可与现有优化正交用于多种 3DGS 变体，并保留原 alpha blending 公式。按场景平均，在大规模城市场景 alpha blending 加速最高 2.93x，在最不均帧最高 5.6x。未见代码链接。

## Project Applicability

- **4dgs-spatial-platform**: 属 CUDA 内核级调度而非 WebGPU/WebGL，但「重 tile 优先 + 离群 tile 跨 CTA 切分 + 逐帧自适应」的负载均衡思想可参考到 Web 端 splat 排序/光栅化任务分派；不改混合公式即可加速值得关注。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2611.12319`): 识别屏幕 tile 工作量不均造成的 SM 级负载不均与长执行尾；持久 kernel 先调度重 tile，并通过轻量逐帧策略把离群 tile 选择性切分到多个 CTA；无需重训或专用硬件，保留原 alpha blending 公式。
- arXiv 摘要: 大规模城市场景 alpha blending 按场景平均最高加速 2.93x、最不均帧最高 5.6x；本次为 replace-cross 公告。

## Updates

- **2026-12-30 [code_released]**: code_released：junharyu/lachesis 作为 2611.12319 实质代码登记（115 代码文件，Apache-2.0，1 star，早期仓库）；原条目维持 watchlist 3.5。 ([link](https://github.com/junharyu/lachesis))
- **2026-12-30 [arxiv_revision]**: arXiv v2 检测：2611.12319 出现 v2；未逐项深读修订内容，原条目维持 watchlist 3.5。 ([link](https://arxiv.org/abs/2611.12319v2))
