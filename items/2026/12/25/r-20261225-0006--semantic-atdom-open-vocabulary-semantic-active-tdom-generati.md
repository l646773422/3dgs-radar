---
schema_version: 1
id: "r-20261225-0006"
title: "Semantic-ATDOM: Open-Vocabulary Semantic Active TDOM Generation from UAV Imagery"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 2.6
target_projects: ["3d-pipeline"]
tags: ["segmentation-editing", "reconstruction"]
url: "https://arxiv.org/abs/2612.40864"
code_status: "placeholder"
code_url: "https://github.com/Vincentqyw/cv-arxiv-daily"
license: null
venue: null
arxiv_id: "2612.40864"
arxiv_version: 2
aliases: ["arxiv:2612.40864"]
related_ids: []
sources: ["arxiv_rss@2026-12-25"]
first_seen: "2026-12-25T05:49:46Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Semantic-ATDOM: Open-Vocabulary Semantic Active TDOM Generation from UAV Imagery

- **ID**: `r-20261225-0006` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2612.40864
- **Code**: https://github.com/Vincentqyw/cv-arxiv-daily (`placeholder`, license: `unknown`)

## One-Liner

Semantic-ATDOM 结合在线 SfM、增量 3DGS 与 2D 开放词汇分割，以可靠性加权映射把像素语义提升到高斯并用多视角融合与启发式过滤生成语义 TDOM，面向 UAV 应急测绘。

## Summary

arXiv:2612.40864v1（cs.CV，2026-12-25）面向 UAV 影像近实时语义 TDOM（True Digital Orthophoto Map）生成，集成在线 SfM、增量 3DGS 优化与 2D 开放词汇分割。方法用层次结构增强增量 3D 高斯优化，通过可靠性加权映射把基础模型的像素级语义标签传播到 3D 高斯；针对跨视角语义标签不一致，引入多视角融合机制用历史与新来影像上下文增量更新高斯语义状态；为稳健正交输出，用启发式策略剔除尺度过大与视角方向支持不足的高斯。在室内场景与现有方法竞争，并在大规模 UAV 场景的语义精度与逐图延迟上持续优于已有方法。项目页 semantic-atdom.pages.dev/，未见代码链接。

## Project Applicability

- **3d-pipeline**: 增量 3DGS + 可靠性加权多视角语义融合与异常高斯（过大尺度/视角支持不足）剔除可迁移到场景分割/干净重建后处理；但场景与数据为 UAV 遥感，需评估对手机随意拍摄的迁移性。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要 (`2612.40864`): 集成在线 SfM、增量 3DGS 与 2D 开放词汇分割；以可靠性加权映射传播语义标签、多视角融合增量更新高斯语义状态，并用启发式剔除过大尺度/视角支持不足的高斯。
- arXiv 摘要: 在室内场景有竞争力，在大规模 UAV 场景的语义精度与逐图延迟上持续优于已有方法；项目页 semantic-atdom.pages.dev/，未见代码链接。

## Updates

- **2027-01-02 [arxiv_revision]**: 里程碑：Semantic-ATDOM（2612.40864）更新至 arXiv v2；未深读修订内容，UAV 遥感场景仍属降优先级，维持 watchlist 2.6。 ([link](https://arxiv.org/abs/2612.40864v2))
