---
schema_version: 1
id: "r-20261225-0004"
title: "Compact and Unified Feed-Forward 4D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.5
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["4dgs-dynamic", "compression-formats", "reconstruction", "sfm-pose-free"]
url: "https://arxiv.org/abs/2612.40687"
code_status: "placeholder"
code_url: "https://github.com/Vincentqyw/cv-arxiv-daily"
license: null
venue: null
arxiv_id: "2612.40687"
arxiv_version: 2
aliases: ["arxiv:2612.40687"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Compact and Unified Feed-Forward 4D Gaussian Splatting

- **ID**: `r-20261225-0004` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.40687
- **Code**: https://github.com/Vincentqyw/cv-arxiv-daily (`placeholder`, license: `unknown`)

## One-Liner

面向未标定同步多视角视频的 pose-free 前馈 4DGS：以参考/前一块 KV-cache 记忆跨 chunk 自回归并做误差引导高斯复用，N3DV/ExoRecon 较 NoPo4D 少 95.2%/93% 高斯、PSNR 高 0.53/1.82 dB。

## Summary

arXiv:2612.40687v1（cs.CV，2026-12-25；延世大学与 ETRI）提出 pose-free 前馈 4D 高斯框架，从静态同步多相机拍摄的未标定视频重建统一紧凑 4D 高斯表示。方法在 NoPo4D 基础上做三项改进：(1) 自回归跨 chunk 重建——每层全局注意力通过 KV cache 保留参考 chunk 记忆与前一 chunk 记忆，复用首 chunk 预测的相机参数到同一坐标系，避免全序列全局注意力开销；(2) 几何与外观分支解耦——几何分支用 DA3 预测深度与相机参数反投影定位高斯，外观分支独立预测 SH 颜色/尺度/旋转/不透明度（每 2×2 像素 patch 一个高斯），运动分支预测前后向线/角速度与非对称时间可见性衰减；(3) 借鉴视频压缩的预测-校正原则，按重建误差在 chunk 内与跨 chunk 复用已重建高斯、仅在误差处分配新高斯，并将选择纳入自回归训练以鼓励高斯跨 chunk 持续存在。在 N3DV 与 ExoRecon 上分别较 NoPo4D 减少 95.2%/93% 高斯，PSNR 提高 0.53 dB/1.82 dB，N3DV chunk 边界抖动下降（N3DV 的 SSIM/LPIPS 略有代价）。未见代码链接。

## Project Applicability

- **3d-pipeline**: 可作为多视角视频到 4DGS 的 pose-free 前馈重建对照：DA3 几何分支 + 外观解耦、KV-cache 记忆与误差引导分配均可复现评估；关注是否开源与训练数据/算力需求。
- **4dgs-spatial-platform**: 直接对口动态 4DGS：高斯数降 93–95% 且统一表示跨 chunk 复用，对动态 4DGS 流式/容器紧凑化与 Web 端显存预算很有参考；注意其输入限定为静态同步多相机、未标定视角，且尚无开源代码。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 全文 (`2612.40687v1`): 针对未标定同步多视角视频的 pose-free 前馈 4DGS；自回归分 chunk 处理，以参考 chunk 与前一 chunk 的 KV cache 维护跨 chunk 一致性，并复用首 chunk 相机参数统一坐标系。
- 全文 §3.3: 几何与外观分支解耦（DA3 深度反投影定位 + 外观分支预测 SH/尺度/旋转/不透明度，每 2×2 像素 patch 一个高斯），双向线/角速度与非对称时间半径衰减建模运动与可见性。
- 全文 §3.5 与引言: 借鉴视频压缩预测-校正，按重建误差在 chunk 内/跨 chunk 复用高斯、仅误差处分配新高斯；N3DV/ExoRecon 较 NoPo4D 高斯少 95.2%/93%、PSNR 高 0.53/1.82 dB，N3DV chunk 边界抖动下降（SSIM/LPIPS 略降）。

## Updates

- **2027-01-02 [arxiv_revision]**: 里程碑：Compact and Unified Feed-Forward 4D Gaussian Splatting（2612.40687）更新至 arXiv v2；本次仅得片段，未深读修订内容，维持 must-read 4.5。 ([link](https://arxiv.org/abs/2612.40687v2))
