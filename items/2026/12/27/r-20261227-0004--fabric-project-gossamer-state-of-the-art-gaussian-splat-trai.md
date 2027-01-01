---
schema_version: 1
id: "r-20261227-0004"
title: "Fabric-Project/Gossamer: State of the Art Gaussian Splat training for Apple Silicon"
kind: "repo"
status: "must-read"
status_reason: "high_impact_direct_fit"
read_depth: "deep"
relevance_score: 4.1
target_projects: ["3d-pipeline"]
tags: ["reconstruction", "sfm-pose-free", "calibration", "relighting-appearance", "ecosystem-tooling"]
url: "https://github.com/Fabric-Project/Gossamer"
code_status: "released"
code_url: "https://github.com/Fabric-Project/Gossamer"
license: "Apache-2.0"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_repo_id:1511567859", "url:https://github.com/Fabric-Project/Gossamer"]
related_ids: []
sources: ["github_radar@2026-12-27", "github_radar@2026-12-28", "github_radar@2026-12-29", "github_radar@2026-12-30", "github_radar@2026-12-31", "github_radar@2027-01-01"]
first_seen: "2026-12-27T05:39:52Z"
last_seen: "2027-01-01T05:45:28Z"
generated_by: "3d前沿管家 (codebuddy)"
human_reviewed: false
---

# Fabric-Project/Gossamer: State of the Art Gaussian Splat training for Apple Silicon

- **ID**: `r-20261227-0004` | **Kind**: `repo` | **Status**: `must-read` (`high_impact_direct_fit`)
- **Link**: https://github.com/Fabric-Project/Gossamer
- **Code**: https://github.com/Fabric-Project/Gossamer (`released`, license: `Apache-2.0`)

## One-Liner

Gossamer 是 Apple Silicon 原生 Swift/Metal 端到端 3DGS 训练应用：VGGT-μ 粗位姿 + SIFT/BA 精解相机 + PPISP 逐相机曝光/白平衡校正 + InstantGS 千步训练，M1 Max 上约 55–120 秒出标准 PLY。

## Summary

Fabric-Project/Gossamer（Apache-2.0 代码，模型权重另有 VGGT-μ MIT 与 DINOv3 License）是 macOS 15+ Apple Silicon 原生 3DGS 训练应用，流程全程经 Metal/MPSGraph 在 GPU 运行：输入照片或视频（自动挑 60–250 帧）、360° 等距柱状图或鱼眼/超广角（求解镜头至 200°+）；VGGT-μ 先估计最多 100 张照片的粗位姿及相似关系，再用 SIFT 匹配与 BA 联合求解全部相机、镜头与点；PPISP 风格逐相机学习曝光、白平衡、暗角与色调曲线，避免把光照烤入 splat；InstantGS 调度以 1000 步（可选 2000/3000）训练并导出标准 3DGS .ply，支持实时预览与照片取舍诊断。README 报告 M1 Max 留出视角：Stump 125 张 55 秒（PSNR 28.10/SSIM 0.824）、Truck 251 张 54 秒（27.18/0.906）、Bonsai 292 张 120 秒（32.89/0.953），训练峰值 6.2 GB GPU 内存。已知问题：相机可能收敛到略弯曲轨迹（8 个测试视频版本中出现 1 次）。Deep 读取 README 与元数据确认上述流程、性能表与许可说明。

## Project Applicability

- **3d-pipeline**: 直接给出 casual 采集→splat 的参考组合：VGGT-μ 粗位姿 + SIFT/BA 精化 + PPISP 色彩校正 + InstantGS 千步训练，覆盖 360°/双鱼眼与自动选帧；虽为 macOS/Swift 原生实现，其模块分工、M1 Max 时延与 6.2 GB 显存预算可作为无标定手机视频/鱼眼输入的对照基线，注意相机路径弯曲已知问题与 DINOv3 权重许可。

## Verification & Evidence

- **Read Depth**: `deep`
- README（Fabric-Project/Gossamer）：Swift + Metal 原生 macOS 应用，输入照片/视频自动挑 60–250 帧，支持 360° 等距柱状图与最高 200°+ 鱼眼/超广角镜头。
- README：VGGT-μ 估计最多 100 张照片粗位姿，SIFT 匹配 + BA 联合求解相机/镜头/点，PPISP 逐相机学习曝光、白平衡、暗角与色调曲线，InstantGS 以 1000/2000/3000 步训练并导出标准 .ply。
- README 性能表（M1 Max 留出视角）：Stump 125 张 55s（PSNR 28.10/SSIM 0.824），Truck 251 张 54s（27.18/0.906），Bonsai 292 张 120s（32.89/0.953）；训练峰值 6.2 GB GPU 内存。
- README 已知问题：相机可能收敛到略弯曲路径，8 个测试视频版本中有 1 次出现；代码 Apache-2.0，VGGT-μ 权重 MIT，DINOv3 编码器为 Meta DINOv3 License。
- GitHub 元数据：Fabric-Project/Gossamer，24 stars、0 forks、Swift、Apache-2.0，更新于 2026-12-27T04:28:48Z。
