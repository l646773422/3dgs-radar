---
schema_version: 1
id: "r-20261218-0082"
title: "sparkjsdev/spark PR #524: Decode SPZ v4 streams as their bytes arrive"
kind: "pr"
status: "must-read"
status_reason: "ecosystem_release"
read_depth: "deep"
relevance_score: 4.6
target_projects: ["4dgs-spatial-platform", "3d-pipeline"]
tags: ["compression-formats", "web-xr-webgpu", "rendering-optimization"]
url: "https://github.com/sparkjsdev/spark/pull/524"
code_status: "released"
code_url: "https://github.com/sparkjsdev/spark/pull/524"
license: "MIT"
venue: null
arxiv_id: null
arxiv_version: null
aliases: ["github_event:989132343#pr:524", "url:https://github.com/sparkjsdev/spark/pull/524"]
related_ids: []
sources: ["github_repo:sparkjsdev/spark@2026-12-18"]
first_seen: "2026-12-18T11:34:01Z"
last_seen: "2026-12-18T11:34:01Z"
generated_by: "3d前沿管家 (antigravity)"
human_reviewed: false
---

# sparkjsdev/spark PR #524: Decode SPZ v4 streams as their bytes arrive

- **ID**: `r-20261218-0082` | **Kind**: `pr` | **Status**: `must-read` (`ecosystem_release`)
- **Link**: https://github.com/sparkjsdev/spark/pull/524
- **Code**: https://github.com/sparkjsdev/spark/pull/524 (`released`, license: `MIT`)

## One-Liner

sparkjsdev/spark PR #524 实现 SPZ v4 ZSTD 流式边下边解：5.83M splat 场景 WASM 峰值内存从 960 MB 骤降至 40 MB（24x），解码耗时缩减 3x 且网络收尾后 10–31 ms 即完成。

## Summary

Spark（World Labs 开源的 Three.js 3DGS 渲染器，MIT，4.1k stars）PR #524 改造了 `rust/spark-lib/src/spz.rs`（+83/-45），改用 `zrip::push::PushDecoder` 在网络字节到达时逐块解码 SPZ v4 的 ZSTD 属性流，每次产出上限 1 MiB（`V4_DECODE_CHUNK`）并立即送入 `poll_sections`，彻底消除此前需缓存整份解压流造成的内存峰值与平方级 drain 开销。该实现还兼容多帧流与可跳过扩展帧，release WASM 包体 gzip 后仅增 3,400 字节。在单核 i7-8700B + Node 24 实测中，`garden`（5.83M splats / 147.4 MB SPZ v4）峰值 WASM 内存从 960 MB 降至 40 MB，解码时间从 17,003 ms 降至 5,502 ms；`truck`（2.54M）内存从 412 MB 降至 40 MB；按 64 KiB 网络流喂入时解码与下载充分重叠，末字节到达后仅 10–31 ms 即可完成，对比原方案的 0.95–16.5 s 实现质变。

## Project Applicability

- **3d-pipeline**: 强化了 SPZ v4（ZSTD 分属性流）作为端侧首选交付格式的工程可行性，导出管线应优先对齐 SPZ v4 规范。
- **4dgs-spatial-platform**: 对移动端浏览器和独立头显（WASM 堆内存极易 OOM）意义重大：恒定 ~40 MB WASM 峰值内存加上下载-解码流水线重叠，使百万级 SPZ v4 场景在纯 Web 环境可实现秒开且防崩溃，可直接接入 Spark 或复用 `zrip::push::PushDecoder` 流式架构。

## Verification & Evidence

- **Read Depth**: `deep`
- github_pr_diff (`rust/spark-lib/src/spz.rs`, +83/-45): 引入 `V4_DECODE_CHUNK = 1 << 20` (1 MiB) 与 `zrip::push::PushDecoder` 边到达边流式解码并直喂 `poll_sections`。
- PR #524 基准（Node 24 release wasm, i7-8700B）: `garden` (5.83M splats, 147.4 MB) WASM 峰值内存 960→40 MB、解码 17,003→5,502 ms；`truck` 412→40 MB、4,489→2,359 ms。
- PR #524 基准: 64 KiB 分块流式输入下，末字节到达后 10–31 ms 即解码完毕（此前 0.95–16.5 s），`spark_rs_bg.wasm` gzip 后仅增 3,400 B。
