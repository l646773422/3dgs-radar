---
schema_version: 1
id: "r-20261221-0014"
title: "ParticleSplat: Self-supervised Object-centric Latent Particle Splatting"
kind: "paper"
status: "watchlist"
status_reason: "promising_reference"
read_depth: "abstract"
relevance_score: 3.3
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "segmentation-editing"]
url: "https://arxiv.org/abs/2609.19463"
code_status: "none"
code_url: "https://github.com/mango-jeongi/awesome-gaussian-splatting"
license: "NOASSERTION"
venue: null
arxiv_id: "2609.19463"
arxiv_version: 2
aliases: ["arxiv:2609.19463", "github_repo_id:1443847490"]
related_ids: []
sources: ["arxiv_rss@2026-12-21"]
first_seen: "2026-12-21T05:39:06Z"
last_seen: "2026-12-25T05:49:46Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# ParticleSplat: Self-supervised Object-centric Latent Particle Splatting

- **ID**: `r-20261221-0014` | **Kind**: `paper` | **Status**: `watchlist` (`promising_reference`)
- **Link**: https://arxiv.org/abs/2609.19463
- **Code**: https://github.com/mango-jeongi/awesome-gaussian-splatting (`none`, license: `NOASSERTION`)

## One-Liner

ParticleSplat 将 Deep Latent Particles 扩展到 3D 潜在粒子空间，以前馈 3DGS 新视角合成目标联合编码多视角，实现无监督物体掩码、可控场景编辑，并提升下游机器人操作任务。

## Summary

ParticleSplat 是自监督物体中心学习方法，把场景分解为表示语义实体的潜在“粒子”，并用前馈 3D Gaussian Splatting 表示这些粒子。它基于 Deep Latent Particles（DLP，粒子具有位置、尺度、外观等属性），针对 DLP 本质为 2D、缺乏显式 3D 空间与几何推理的局限，利用潜在粒子与 3D 高斯原语的结构相似性，引入以新视角合成目标训练的 3D 潜在粒子空间：模型联合编码多视角图像与相机位姿到共享 3D 物体中心潜在空间，再把粒子变换为粒子对齐的 3D 高斯并合成完整场景。作者在仿真与真实数据上表明该形式天然学习无监督物体掩码，支持在潜在空间修改粒子以移动物体等可控 3D 场景编辑，并提升机器人操作下游任务表现。未提及开源代码。

## Project Applicability

- **3d-pipeline**: 其粒子化物体中心 3DGS 与无监督掩码思路可参考用于场景分解、物体级编辑与下游交互；属前馈物体中心表示研究，距离移动端重建/压缩管线仍有距离。

## Verification & Evidence

- **Read Depth**: `abstract`
- arXiv 摘要: 将潜在粒子扩展为 3D 粒子空间并以新视角合成目标训练，把粒子变换为粒子对齐的 3D 高斯重建全场景，无监督学习物体掩码并支持潜在空间移动物体的场景编辑。

## Updates

- **2026-12-25 [code_released]**: 检测到的仓库 mango-jeongi/awesome-gaussian-splatting 是 3DGS 论文聚合的 awesome list 研究数据库（README 为精选论文目录，仅索引 ParticleSplat 的 arXiv/项目页），并非官方代码实现；不视为代码发布，原条目保持 watchlist。 ([link](https://github.com/mango-jeongi/awesome-gaussian-splatting))
- **2026-12-25 [arxiv_revision]**: 检测到 arXiv v2（2609.19463v2）；本次未逐项深读核验修订内容，原条目保持 watchlist 跟踪。 ([link](https://arxiv.org/abs/2609.19463v2))
