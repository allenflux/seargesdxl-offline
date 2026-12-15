# SeargeSDXL

简体中文 · [English](README.en.md)

## 简介

将 SDXL 工作流中的提示词、模型参数、条件混合和 ControlNet 配置组织成可复用的处理链。

**主要功能**

- 通过 `base_vs_refiner_ratio` 分配基础模型和精修模型的采样比例
- 分别调节高分辨率阶段的放大倍数、降噪和细节增强
- 可在解码或放大后接入自定义处理

<details>
<summary>常用参数的可选值</summary>

- [Generation Parameters v2](docs-cn/ports-02.md#node-15) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal`
- [High Resolution v2](docs-cn/ports-02.md#node-16) · `hires_mode`  
  `none` · `simple - fast` · `normal`

</details>

<a name="catalog"></a>

[查看全部 72 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>混合提示条件并放大成图</summary>

将基础模型、提示词混合与采样参数串成可复用的生成流程。先解码预览构图，确认后再放大，也可在解码或放大后接入自定义处理步骤。

相关节点　[Checkpoint Loader (Searge)](docs-cn/ports-04.md#node-31) · [Condition Mixing v2](docs-cn/ports-01.md#node-10) · [Generation Parameters v2](docs-cn/ports-02.md#node-15) · [High Resolution v2](docs-cn/ports-02.md#node-16)

![混合提示条件并放大成图](docs-cn/art/workflow.svg)

![Checkpoint Loader (Searge) 接线图](docs-cn/art/node-031.svg)

</details>

<details>
<summary>整数乘加运算</summary>

将 `7`、`6` 和 `5` 依次代入表达式 `a * b + c`。

示例节点　[Integer Math](docs-cn/ports-05.md#node-46)

![整数乘加运算](docs-cn/art/node-046.svg)

</details>

## ComfyUI 工作流

[整数乘加运算 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/129-integer-math.json)

预览文本应包含 `47`。

[用 SDXL Reborn 4.3 分层编写提示词 · JSON](workflow/Searge-SDXL-Reborn-v4_3.json)

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install seargesdxl-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Condition Mixing v2`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# seargesdxl-offline

Offline-ready, memory-guarded repackaging of [SeargeSDXL](https://github.com/SeargeDP/SeargeSDXL) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`1` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `2` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `1` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
