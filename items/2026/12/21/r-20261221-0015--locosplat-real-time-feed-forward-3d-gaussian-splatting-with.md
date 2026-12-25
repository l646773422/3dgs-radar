---
schema_version: 1
id: "r-20261221-0015"
title: "LoCoSplat: Real-Time Feed-Forward 3D Gaussian Splatting with Minimal 3D Reasoning"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.6
target_projects: ["3d-pipeline", "4dgs-spatial-platform"]
tags: ["reconstruction", "sfm-pose-free", "rendering-optimization"]
url: "https://arxiv.org/abs/2610.04351"
code_status: "none"
code_url: "https://github.com/swang3081/LoCoSplat"
license: "MIT"
venue: null
arxiv_id: "2610.04351"
arxiv_version: 3
aliases: ["arxiv:2610.04351", "github_repo_id:1411405988"]
related_ids: ["r-20261218-0034", "r-20261218-0037", "r-20261218-0050"]
sources: ["arxiv_rss@2026-12-21", "arxiv_rss@2026-12-24"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# LoCoSplat: Real-Time Feed-Forward 3D Gaussian Splatting with Minimal 3D Reasoning

- **ID**: `r-20261221-0015` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2610.04351
- **Code**: https://github.com/swang3081/LoCoSplat (`none`, license: `MIT`)

## One-Liner

LoCoSplat 以固定细/粗网格局部平均 + 0.14M 点式 MLP 取代 17M 稀疏 3D U-Net，实现实时前馈 3DGS：6 视角 33 ms（30.3 FPS），较 VolSplat 快 4.2×、显存降 85%，RealEstate10K 多视角数均达 SOTA。

## Summary

LoCoSplat 面向前馈 3DGS 的多视角聚合：保留深度引导的体素对齐管线（冻结 DepthAnythingV2 ViT-B 提供单目特征、局部窗口跨视角 Transformer 构建 64 个逆深度候选的平面扫描代价体、UniMatch 风格回归器与 DPT 头输出全分辨率深度和 132 维像素特征），把每个像素反投影并按 v=0.001 体素化为锚点，每个占据体素生成一个高斯。其核心观察是高斯为局部原语：颜色与位置由锚点自身像素决定，3D 阶段只需从邻域补足尺度、旋转与不透明度；由于细体素下 99.6% 锚点无占据邻居，该方法将点特征线性投影到 16 维后在细网格与粗网格（H=0.128）做无参数固定平均，再用 0.14M 参数点式 MLP 残差融合并解码高斯属性，整个编码器可作为一个 fp16 CUDA 图运行，无需重型 3D 网络或动态稀疏计算。作者报告在 RealEstate10K 上 6/12/24 视角的 PSNR、SSIM、LPIPS 全部领先，24 视角较 VolSplat +3.3 PSNR，并在 ACID 零样本与 ScanNet 微调上保持优势；单张 RTX PRO 6000 上 6 视角重建 33.0 ms（30.3 FPS），较 VolSplat 快 4.2×（同 fp32 精度 2.4×），推理峰值显存降低约 85%（摘要口径 6.7× 更少推理显存），训练快 2.7×（24 视角 5.9×）。未在上下文发现开源代码链接。

## Project Applicability

- **3d-pipeline**: 可作为实时前馈 3DGS 重建的新 SOTA 基线：极简局部网格平均替代重型 3D U-Net，33 ms/6 视角、显存降 85%，适合移动端/无位姿视频采集场景的快速预览与在线重建候选项；待代码发布后验证在非 RealEstate10K 分布上的鲁棒性。
- **4dgs-spatial-platform**: 30 FPS 级前馈重建与显著降低的峰值显存可为 Web/边缘端快速生成可播放 3DGS 资产提供上游参考；本身不涉及 4D 动态或 Web 渲染。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML (`2610.04351v1`): 深度引导管线（冻结 DepthAnythingV2 ViT-B + 平面扫描代价体 + DPT 头）将像素反投影体素化为锚点，每个占据体素生成一个高斯。
- arXiv HTML: 3D 阶段无学习型 3D 网络，仅将 132 维点特征线性投影到 16 维，在细/粗网格（H=0.128）做固定局部平均，再由 0.14M 点式 MLP 与点式头解码高斯属性。
- arXiv HTML: RealEstate10K 上 6/12/24 视角 PSNR、SSIM、LPIPS 均领先，24 视角较 VolSplat +3.3 PSNR；6 视角在单张 RTX PRO 6000 上 33.0 ms（30.3 FPS），快 4.2×、峰值显存降 85%，训练快 2.7×（24 视角 5.9×）。

## Updates

- **2026-12-25 [code_released]**: 官方仓库 swang3081/LoCoSplat 已开源（MIT，README 标注 ICLR 2027）：含 305 个代码文件与 v1.0.0 权重，RealEstate10K 6/12/24 视角 checkpoint PSNR 31.51/31.47/30.57，6 视角 33 ms；已更新 code_url/code_status。 ([link](https://github.com/swang3081/LoCoSplat))
- **2026-12-25 [arxiv_revision]**: 检测到 arXiv v3（2610.04351v3）；本次未逐项核验 v2→v3 修订内容；方法与代码细节已由官方仓库 README/代码补充核验。 ([link](https://arxiv.org/abs/2610.04351v3))
