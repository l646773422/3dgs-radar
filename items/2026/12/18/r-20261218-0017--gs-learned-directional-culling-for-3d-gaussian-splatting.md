---
schema_version: 1
id: "r-20261218-0017"
title: "Ω-GS: Learned Directional Culling for 3D Gaussian Splatting"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.7
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["rendering-optimization", "pruning-distillation"]
url: "https://arxiv.org/abs/2612.26984"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.26984"
arxiv_version: 1
aliases: ["arxiv:2612.26984"]
related_ids: []
sources: ["arxiv_api@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# Ω-GS: Learned Directional Culling for 3D Gaussian Splatting

- **ID**: `r-20261218-0017` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.26984
- **Code**: `none`

## One-Liner

为每个高斯附加一阶球谐视角门控锥，在投影前跳过视角外原语，几乎零开销实现 1.5x–1.87x 额外渲染加速（叠加剪枝在 gsplat 达 11.9x）。

## Summary

Ω-GS 指出全局剪枝必须在所有视角共享同一组原语，因此无法安全移除仅在少数视角有贡献的高斯。论文为每个高斯引入极轻的一阶球谐方向门控函数 s_i(d_i) = n_i·d_i - b_i，对应一个可视半角为 arccos(b_i) 的保留锥，在投影阶段之前直接跳过锥外原语。训练采用软门控到硬门控两阶段方案，结合按 tile 覆盖加权的渲染代价正则项，优先关闭大面积高开销高斯的无效视角并让其余高斯联合补偿画质。实测在投影 kernel 中仅增加 0.4–2.5% 帧耗时；在同等 8K 速度（均值 1.50x 提速）下比进一步全局剪枝高 0.50 dB PSNR；在 Mip-NeRF 360 9 个场景上对 MaskGaussian 叠加门控实现 4K 1.87x 提速且仅损 0.15 dB；与全局剪枝及 HiGS 组合在 gsplat 上最高实现 11.9x 加速。

## Project Applicability

- **3d-pipeline**: 直接兼容 gsplat 训练与 MaskGaussian 等全局剪枝管线，可作为端侧导出前的最后一阶段后处理优化；需关注后续开源实现及自定义属性在 SOG/SPZ 扩展字段中的承载方式。
- **4dgs-spatial-platform**: 每个原语仅需存一个单位向量与阈值（4 个标量，可量化压缩），在 WebGL2/WebGPU 投影或排序前做一次点积即可大幅削减参与排序与光栅化的可见 splat 数，高度契合头显 72/90Hz 与移动端算力预算。

## Verification & Evidence

- **Read Depth**: `deep`
- arxiv_html (Sec 3.2): 一阶球谐门控等价于单位轴向与阈值点积 s_i(d_i)=n_hat_i·d_i-b_i，定义半角 arccos(b_i) 保留锥并在投影前剔除。
- arxiv_html (Sec 1 & Abstract): 投影 kernel 中门控仅增 0.4–2.5% 帧时；13 场景同等 8K 速度（1.50x 加速）下比继续全局剪枝高 0.50 dB PSNR。
- arxiv_html (Abstract): Mip-NeRF 360 上对 MaskGaussian 叠加门控获 4K 1.87x 加速（PSNR 降 0.15 dB）；叠加全局剪枝与 HiGS 在 gsplat 上最高 11.9x 提速。
- arxiv_html (Sec 1): 软到硬两阶段联合训练加 tile 覆盖加权正则，让剩余原语自动补偿被剔除原语的颜色细节。
