---
schema_version: 1
id: "r-20261225-0009"
title: "C$^3$Splat: Causal Cross-View Compression for Feed-Forward 3D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.0
target_projects: ["3d-pipeline"]
tags: ["compression-formats", "reconstruction"]
url: "https://arxiv.org/abs/2612.41138"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.41138"
arxiv_version: 1
aliases: ["arxiv:2612.41138"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# C$^3$Splat: Causal Cross-View Compression for Feed-Forward 3D Gaussian Splatting

- **ID**: `r-20261225-0009` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.41138
- **Code**: `none`

## One-Liner

C³Splat 将前馈 3DGS 特征压缩建模为跨视角因果熵建模：后续视角熵模型以已解码参考特征、预测深度与相机几何为条件，8 视角 DL3DV 上相对 CodecSplat 的 PSNR BD-rate 为 -21.26%。

## Summary

arXiv:2612.41138v1（cs.CV，2026-12-25）指出前馈 3DGS 压缩方法 CodecSplat 等按视角独立熵编码多视角中间特征，未利用跨视角冗余。C³Splat 提出因果跨视角压缩框架：按确定视角顺序编码，首视角用单视角分层先验，后续视角熵模型条件于已解码参考视角特征、其预测深度与相机参数（仅用解码端可见信息）。对每个已解码参考特征，用其预测深度与相机几何前向 splat 到当前视角，并带有效性掩码、投影深度与位移描述符做几何对齐的学习聚合；聚合特征经条件编码映射为多尺度跨视角条件，对分层 VAE 先验的均值/尺度做残差修正（先验感知跨视角细化），编解码端一致的参数化用于算术编解码。实验在 DL3DV 与 RE10K 上优于 CodecSplat 及适配多视角图像压缩熵模型的变体；8 视角 DL3DV-Benchmark 上相对 CodecSplat 的 PSNR BD-rate 为 -21.26%；额外分析显示码率节省与视角几何重叠强相关，并随输入视角数增加。未见代码链接。

## Project Applicability

- **3d-pipeline**: 针对前馈 3DGS 的中间特征/潜在表示熵编码，可参考其跨视角条件化与几何对齐聚合来压低前馈重建码率；面向 CodecSplat 类可学习编解码器，不等同于 SOG/SPZ 容器层压缩，需评估接入成本与实时性。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 全文 (`2612.41138v1`): 将前馈 3DGS 特征压缩建模为跨视角因果熵建模，按确定顺序编码；后续视角熵模型条件于已解码视角特征、预测深度与相机参数，不传输额外几何信息。
- 全文 §4: 对每个已解码参考视角特征用其预测深度与相机几何前向投影到当前视角，带可靠性掩码的几何对齐聚合 + 先验感知跨视角条件细化均值/尺度；编解码端一致参数化用于算术编码。
- 摘要/全文: 8 视角 DL3DV-Benchmark 上相对 CodecSplat 的 PSNR BD-rate 为 -21.26%，在 DL3DV/RE10K 上优于 CodecSplat 及跨视角熵模型变体；码率节省与视角几何重叠强相关并随输入视角数增加。
