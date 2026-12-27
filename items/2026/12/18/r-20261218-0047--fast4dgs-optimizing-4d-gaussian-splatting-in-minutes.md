---
schema_version: 1
id: "r-20261218-0047"
title: "Fast4DGS: Optimizing 4D Gaussian Splatting in Minutes"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.7
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["4dgs-dynamic", "reconstruction", "pruning-distillation"]
url: "https://arxiv.org/abs/2612.21437"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.21437"
arxiv_version: 2
aliases: ["arxiv:2612.21437"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-27T05:39:52Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Fast4DGS: Optimizing 4D Gaussian Splatting in Minutes

- **ID**: `r-20261218-0047` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.21437
- **Code**: `none`

## One-Liner

利用动态高斯局部 Hessian 块状结构实现并行局部牛顿法二阶优化，将 4DGS 重建训练速度提升 5x。

## Summary

Fast4DGS 发现每个动态高斯的局部 Hessian 呈现明显块结构，因此将高斯参数划分为紧凑参数块并跨高斯并行求解局部牛顿系统，避免构建全局 Hessian。同时引入时空高误差 tile 跟踪监督与贡献感知密度控制（聚焦欠重建区并剪枝低效高斯），在多组基准上取得 5x 优化加速且保持渲染质量。

## Project Applicability

- **3d-pipeline**: 二阶分块牛顿求解与误差加权剪枝大幅缩短 4DGS 生产耗时，具备很强工程落地价值。
- **4dgs-spatial-platform**: 更快的 4DGS 资产生成与贡献感知剪枝有助于提升动态内容供给效率。

## Verification & Evidence

- **Read Depth**: `abstract`
- 摘要：分块并行局部牛顿优化 + 时空选定 tile 监督 + 贡献感知剪枝，实现 5x 4DGS 优化提速。

## Updates

- **2026-12-27 [arxiv_revision]**: arXiv v2（2026-12-22）文件由 1.56 MB 增至 13.95 MB，摘要未变，推测补充了实验或附录；建议后续核查新增结果，维持 watchlist 3.7。 ([link](https://arxiv.org/abs/2612.21437v2))
