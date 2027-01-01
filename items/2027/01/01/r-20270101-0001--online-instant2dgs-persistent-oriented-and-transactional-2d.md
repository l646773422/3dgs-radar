---
schema_version: 1
id: "r-20270101-0001"
title: "Online-Instant2DGS: Persistent, Oriented, and Transactional 2D Gaussian Splatting for High-Speed Online Surface Mapping"
kind: "paper"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.1
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "rendering-optimization"]
url: "https://arxiv.org/abs/2612.49609"
code_status: "none"
code_url: null
license: null
venue: null
arxiv_id: "2612.49609"
arxiv_version: 1
aliases: ["arxiv:2612.49609"]
related_ids: ["r-20261231-0033"]
sources: ["arxiv_rss@2027-01-01"]
first_seen: "2027-01-01T05:45:28Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Online-Instant2DGS: Persistent, Oriented, and Transactional 2D Gaussian Splatting for High-Speed Online Surface Mapping

- **ID**: `r-20270101-0001` | **Kind**: `paper` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://arxiv.org/abs/2612.49609
- **Code**: `none`

## One-Liner

UCAS 的 Online-Instant2DGS 用常驻 CUDA Graph 实现在线 2DGS 表面建图：较 2DGS-SLAM 快 23.6×/41.8×（18.14/10.23 ms 每帧），按首观测定向的单面可见性把早视角漂移降 55%/74%，深度方差读出使网格 F1 升 0.63–2.18 点。

## Summary

UCAS 单人预印本提出 Online-Instant2DGS：面向已定位 RGB-D 流的高速在线 2DGS 表面建图 GPU 引擎。继承 InstantGS 的六槽 LRU CUDA Graph 缓存、五趟基数排序与 FP16 Adam 状态，并新增：逐盘缓存射线-平面因子 Φ(M)=(C,h) 使每盘每视角只反传一次几何雅可比；RGB-D 解析伴随与颜色/深度双残差瓦片门控；保留近期帧加 48 视角固定池的有界全局回放；按首观测定向磁盘并在插入、训练、读出全程执行单面可见性测试 v=1[n·(c−x)>0]；在线累积深度二阶矩 S2 给出沿射线深度标准差 σz 供融合前剔除歧义射线；事务化地图用 staged 层与剔除掩码防止回放撤销编辑。结果：8 个 Replica 场景 Standard 匹配 2DGS-SLAM 15 步且快 23.59×（18.14 ms/帧），Fast 自适应 3–9 步达 41.83×（10.23 ms/帧），两者最终深度更准但即时深度误差约增 2 mm；6 个 ScanNet + 2 个 Replica 上早视角漂移降 55%/74%；3 个 ScanNet 场景网格 F1 提升 0.63–2.18 个百分点；回顾性实验显示逆转旧盘扩张可降早期误差 29.16 mm 但增晚期误差 44.21 mm。依赖已定位 RGB-D 输入而非手机 RGB 单目，已读水合正文未见代码链接。

## Project Applicability

- **3d-pipeline**: 其共享几何雅可比、单面可见性测试、双残差门控与深度方差读出可作为 2DGS/gsplat 训练速度与表面质量改进参考；输入要求已定位 RGB-D，迁移到手机单目管线需先补位姿来源。

## Verification & Evidence

- **Read Depth**: `deep`
- arXiv HTML 摘要：8 个 Replica 场景 Standard 快 23.59×（18.14 ms/帧）、Fast 41.83×（10.23 ms/帧），最终深度更准但即时深度误差约增 2 mm
- arXiv HTML 贡献与可见性节：按首观测定向磁盘并以 v=1[n·(c−x)>0] 单面测试约束插入/训练/读出；6 ScanNet + 2 Replica 早视角漂移降 55%/74%
- arXiv HTML 方法：在线累积 S2 计算 σz=sqrt(max(0,S2/A−D²)) 标记歧义射线，3 个 ScanNet 网格 F1 升 0.63–2.18 点；事务化地图用 staged 层与失效掩码防回放撤销编辑
- arXiv HTML 方法：继承 InstantGS 六槽 LRU CUDA Graph 与基数排序，逐盘缓存 Φ(M)=(C,h) 合并像素梯度，深度伴随与颜色共用反向遍历
