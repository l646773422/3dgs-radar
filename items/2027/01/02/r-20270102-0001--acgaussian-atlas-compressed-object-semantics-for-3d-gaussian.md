---
schema_version: 1
id: "r-20270102-0001"
title: "ACGaussian: Atlas-Compressed Object Semantics for 3D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.1
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["compression-formats", "segmentation-editing"]
url: "https://arxiv.org/abs/2612.41929"
code_status: "released"
code_url: "https://github.com/CCSunrain/ACGaussian"
license: "MIT (bundled rasterizer/COLMAP reader non-commercial)"
venue: "AAAI 2027"
arxiv_id: "2612.41929"
arxiv_version: null
aliases: ["arxiv:2612.41929", "url:https://huggingface.co/papers/2612.41929"]
related_ids: []
sources: ["huggingface_daily@2027-01-02"]
first_seen: "2027-01-02T05:50:16Z"
last_seen: "2027-01-02T05:50:16Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ACGaussian: Atlas-Compressed Object Semantics for 3D Gaussian Splatting

- **ID**: `r-20270102-0001` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.41929
- **Code**: https://github.com/CCSunrain/ACGaussian (`released`, license: `MIT (bundled rasterizer/COLMAP reader non-commercial)`)
- **Venue**: AAAI 2027

## One-Liner

深大/中大 ACGaussian（AAAI 2027，MIT 代码）对已训练语义 3DGS 做后处理压缩：区域共享基向量+逐点自编码器+语义/渲染感知率失真字典，3D-OVS 四场景语义层 625.9→0.8 MB、mIoU 86.2（原 86.7），几何与渲染接口不变。

## Summary

深圳大学与中山大学提出 ACGaussian：在保持高斯几何与下游渲染接口不变的前提下，对已训练语义 3DGS 的逐高斯高维语义特征做后处理压缩。方法先用训练视角 mask 提议与逐高斯 alpha 贡献识别 3D 共享区域，经独立逐点自编码器把源特征投影到 16 维隐空间；再以语义与渲染感知的率失真优化构建结构化字典（共享基、分配索引、残差码字），在率失真约束下自适应选择共享粒度与残差容量。解码时一次性按原高斯序号恢复每个高斯的特征向量，标准语义 3DGS 渲染无需改动。论文报告四个 3D-OVS 场景语义存储平均由 625.9 MB 降至 0.8 MB，mIoU 86.7→86.2（仅降 0.5 点），定位精度 98.3→100.0%；AAAI 2027 接收，官方代码 CCSunrain/ACGaussian（MIT，2 stars；内置光栅化器与 COLMAP 读取组件为非商用 Gaussian-Splatting 许可）。

## Project Applicability

- **3d-pipeline**: 后处理语义特征压缩（区域共享+隐空间字典）可迁移到带语义/开放词汇特征的 3DGS 资产导出，显著压缩语义载体体积而不重训；注意部分第三方组件为非商用许可，需分项核查。
- **4dgs-spatial-platform**: 语义查询/分割层常主导 3DGS 资产体积，该码流以一次性解码还原原序号特征、不改渲染接口，可作为语义增强资产分发参考；解码器为 PyTorch 离线流程，非 Web 运行时。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 2612.41929 摘要：post-hoc 语义码流，保持几何与渲染接口不变；3D-OVS 载体 625.9→0.8 MB，mIoU 86.2 vs 86.7
- arXiv HTML 引言/方法：区域共享利用训练视角 mask 提议与 alpha 贡献识别 3D 共享区域；独立逐点自编码器投影至低维隐空间；语义/渲染感知率失真优化构建共享基、分配索引与残差码字
- GitHub README 结果表：四个 3D-OVS 场景平均语义存储 625.9→0.8 MB、mIoU 86.7→86.2、定位精度 98.3→100.0；仓储仅压缩语义层
- GitHub 元数据/README：CCSunrain/ACGaussian，MIT，2 stars，AAAI 2027 官方实现；内置光栅化器与 COLMAP reader 适用非商用 Gaussian-Splatting 许可
