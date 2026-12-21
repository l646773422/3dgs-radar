---
schema_version: 1
id: "r-20261221-0019"
title: "CalibGS: Calibrated Selective Geometric Completion for 3D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.3
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "filtering-denoising", "calibration"]
url: "https://arxiv.org/abs/2612.03163"
code_status: "released"
code_url: "https://github.com/zqeslwyz/CalibGS"
license: null
venue: null
arxiv_id: "2612.03163"
arxiv_version: 1
aliases: ["arxiv:2612.03163"]
related_ids: ["r-20261218-0048", "r-20261218-0014", "r-20261218-0057"]
sources: ["arxiv_rss@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-21T05:39:06Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# CalibGS: Calibrated Selective Geometric Completion for 3D Gaussian Splatting

- **ID**: `r-20261221-0019` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.03163
- **Code**: https://github.com/zqeslwyz/CalibGS (`released`, license: `unknown`)

## One-Liner

CalibGS 将 3DGS 致密化重构为风险评估三动作决策（自由传播/平面约束/拒绝），在 0.20M 高斯预算下稀疏视角 DTU 达 24.18 dB PSNR、0.694 mm Chamfer（较 GaussianPro 降 31.4%），代码已开源。

## Summary

CalibGS 针对 3DGS 依赖稀疏 SfM 初始化、在弱纹理或稀疏观测区域盲目致密化易产生浮点、厚表面与不一致几何的问题，把致密化重构为校准的选择性几何补全决策。标准 3DGS 预热后，对高残差、低不透明度或局部稀疏支撑产生的分裂/克隆候选，提取多视角几何证据：轨迹支持、三角化几何、重投影一致性、跨视角梯度一致性、局部平面结构与纹理强度等。方法以留出相机上短局部优化后重投影误差或深度不一致增量定义“早期候选损伤”代理，用 MLP 预测并经单调等张校准得到损伤概率；低风险候选自由传播，中风险且有平面支持者施加表面约束，其余拒绝。作者报告在匹配的 0.20M 高斯预算下，稀疏视角 DTU 达 24.18 dB PSNR 与 0.694 mm Chamfer 距离，较 GaussianPro 降低 Chamfer 31.4%、深度不一致 36.6%；DTU 校准划分上风险预测器达 0.836 AUROC 与 0.024 ECE，并在 Replica、Tanks and Temples、Mip-NeRF 360 的弱纹理/稀疏区域改善几何与跨视角一致性。代码位于 https://github.com/zqeslwyz/CalibGS 。

## Project Applicability

- **3d-pipeline**: 与移动端稀疏视角采集强相关：将致密化改为可校准的风险决策，可直接减少弱纹理墙面/地面上的浮点与厚表面并提升几何一致性；代码已开源，可优先在手机视频重建场景复现其风险特征与三动作策略。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML (`2612.03163v1`): 将致密化重构为三动作决策：以轨迹支持、三角化几何、重投影一致性、跨视角梯度一致性与局部平面结构预测候选的早期留出视角损伤风险。
- arXiv HTML: 在留出相机上以短局部优化后的重投影误差或深度不一致增量定义损伤代理，用 MLP 预测并经单调等张校准得到概率；低风险自由传播、中风险且有平面支持者做表面约束、其余拒绝。
- arXiv HTML: 0.20M 高斯预算下稀疏视角 DTU 达 24.18 dB PSNR 与 0.694 mm Chamfer 距离，Chamfer 较 GaussianPro 降 31.4%、深度不一致降 36.6%；风险预测器 0.836 AUROC / 0.024 ECE。
- arXiv HTML: 项目代码与 3DGS 模型位于 https://github.com/zqeslwyz/CalibGS 。
