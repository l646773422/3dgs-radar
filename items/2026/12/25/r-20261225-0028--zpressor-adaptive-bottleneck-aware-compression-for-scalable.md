---
schema_version: 1
id: "r-20261225-0028"
title: "ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.9
target_projects: ["3d-pipeline"]
tags: ["compression-formats", "sfm-pose-free", "reconstruction", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.38455"
code_status: "released"
code_url: "https://github.com/ziplab/ZPressor"
license: "MIT"
venue: null
arxiv_id: "2612.38455"
arxiv_version: null
aliases: ["arxiv:2612.38455", "url:https://huggingface.co/papers/2612.38455", "github_repo_id:992525113"]
related_ids: []
sources: ["huggingface_daily@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-31T05:47:51Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ZPressor++: Adaptive Bottleneck-Aware Compression for Scalable Feed-Forward NVS

- **ID**: `r-20261225-0028` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.38455
- **Code**: https://github.com/ziplab/ZPressor (`released`, license: `MIT`)

## One-Liner

ZPressor++ 是 pose-free、query-agnostic 视角压缩框架：用多尺度球面 RBF 相似度矩阵与指数谱熵自适应定锚点数，确定性最大覆盖选锚并聚合同邻域支持视图，统一适用于显式 3DGS 与 latent NVS。

## Summary

arXiv:2612.38455（cs.CV；huggingface_daily 发现）观察前馈 NVS 的两大范式——显式 3DGS 与 latent NVS transformer——随视图密度增大急剧退化：像素对齐 3DGS 预测冗余图元并把轻微跨视角深度误差放大为双表面、floaters 与 OOM；latent NVS 的稠密自注意力呈二次减速与注意力稀释。现有压缩依赖固定锚预算与干净位姿，或每次查询相机重建 target-aware merge tree。ZPressor++ 是 pose-free、query-agnostic 的视角压缩框架，同时适用显式 3DGS 与 latent NVS：仅作用于编码视觉特征，构造多尺度球面 RBF 相似度矩阵并以其指数谱熵确定所需锚点数，用同一 kernel 通过确定性最大覆盖选锚，并将每个锚链接到有界重叠的相似支持视图邻域；跨视角特征用 log-affinity 注意力偏置经压缩比条件 AdaLN-Zero 块与零初始化残差门融合。作者在 DL3DV-10K、RealEstate10K 与零样本 ACID、最多 120 输入视角上跨六个显式 3DGS 与 latent NVS backbone 评估：每个 backbone 单一 checkpoint 即可避免显存耗尽并自动适配锚容量而无需重调，同时显著加速稠密 latent NVS 渲染并持续提升重建保真。未见代码链接。

## Project Applicability

- **3d-pipeline**: 对多视角/稠密视角输入的前馈 3DGS 与 latent NVS 都是通用的视角 token 压缩前端，可用于控制显存与冗余图元；仅摘要，需评估在自有 backbone 上的接入与训练成本。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.38455`): ZPressor++ 为 pose-free、query-agnostic 视角压缩，构造多尺度球面 RBF 相似度矩阵并以指数谱熵定锚数，确定性最大覆盖选锚并链接有界重叠邻域支持视图，以 log-affinity 偏置 + AdaLN-Zero 融合。
- arXiv 摘要: 在 DL3DV-10K、RealEstate10K 与零样本 ACID、最多 120 视角上跨六个显式 3DGS/latent NVS backbone，单一 checkpoint 避免 OOM 并自动适配锚容量，加速稠密 latent NVS 渲染并提升保真；未见代码链接。

## Updates

- **2026-12-31 [code_released]**: code_released：ziplab/ZPressor 作为 2612.38455 实质代码登记（MIT，470 代码文件，194 stars）；原条目由 3.9 观察上调至 4.0，权重与训练数据发布情况待核 README。 ([link](https://github.com/ziplab/ZPressor))
