<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="SeargeSDXL · 组合多组提示条件，采样后继续放大图像"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/129-integer-math.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

将 SDXL 工作流中的提示词、模型参数、条件混合和 ControlNet 配置组织成可复用的处理链。可在 VAE 解码或放大后接入自定义处理步骤。

## 使用示例

![加载基础模型 → 编写并混合提示条件 → 设置采样参数 → 解码后继续放大](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.6**　·　**72** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install seargesdxl-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Debug Printer**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Debug Printer](docs-cn/ports-01.md#node-1) | `SeargeDebugPrinter` | 1 / 2 | `SRG_DATA_STREAM` |
| [Magic Box Pipeline Start](docs-cn/ports-01.md#node-2) | `SeargePipelineStart` | 1 / 2 | `SRG_DATA_STREAM` |
| [Magic Box Pipeline Terminator](docs-cn/ports-01.md#node-3) | `SeargePipelineTerminator` | 0 / 1 | 执行终点 |
| [Searge&#x27;s Magic Box for SDXL](docs-cn/ports-01.md#node-4) | `SeargeMagicBox` | 3 / 2 | `SRG_DATA_STREAM` · `SRG_STAGE_OUTPUT` |
| [After Upscaling](docs-cn/ports-01.md#node-5) | `SeargeCustomAfterUpscaling` | 1 / 0 | `IMAGE` |
| [After VAE Decode](docs-cn/ports-01.md#node-6) | `SeargeCustomAfterVaeDecode` | 1 / 0 | `IMAGE` |
| [SeargePreviewImage](docs-cn/ports-01.md#node-7) | `SeargePreviewImage` | 1 / 1 | `IMAGE` |
| [Separator](docs-cn/ports-01.md#node-8) | `SeargeSeparator` | 0 / 0 | 无输出端口 |
| [Advanced Parameters v2](docs-cn/ports-01.md#node-9) | `SeargeAdvancedParameters` | 6 / 1 | `SRG_DATA_STREAM` |
| [Condition Mixing v2](docs-cn/ports-01.md#node-10) | `SeargeConditionMixing` | 0 / 1 | `SRG_DATA_STREAM` |
| [Conditioning Parameters v2](docs-cn/ports-02.md#node-11) | `SeargeConditioningParameters` | 9 / 1 | `SRG_DATA_STREAM` |
| [Controlnet Models Selector v2](docs-cn/ports-02.md#node-12) | `SeargeControlnetModels` | 6 / 1 | `SRG_DATA_STREAM` |
| [Custom Prompt Mode v2](docs-cn/ports-02.md#node-13) | `SeargeCustomPromptMode` | 0 / 1 | `SRG_DATA_STREAM` |
| [FreeU v2](docs-cn/ports-02.md#node-14) | `SeargeFreeU` | 6 / 1 | `SRG_DATA_STREAM` |
| [Generation Parameters v2](docs-cn/ports-02.md#node-15) | `SeargeGenerationParameters` | 10 / 1 | `SRG_DATA_STREAM` |
| [High Resolution v2](docs-cn/ports-02.md#node-16) | `SeargeHighResolution` | 9 / 1 | `SRG_DATA_STREAM` |
| [Image Saving v2](docs-cn/ports-02.md#node-17) | `SeargeImageSaving` | 11 / 1 | `SRG_DATA_STREAM` |
| [Image to Image and Inpainting v2](docs-cn/ports-02.md#node-18) | `SeargeImage2ImageAndInpainting` | 3 / 1 | `SRG_DATA_STREAM` |
| [Lora Selector v2](docs-cn/ports-02.md#node-19) | `SeargeLoras` | 10 / 1 | `SRG_DATA_STREAM` |
| [Model Selector v2](docs-cn/ports-02.md#node-20) | `SeargeModelSelector` | 3 / 1 | `SRG_DATA_STREAM` |
| [Operating Mode v2](docs-cn/ports-03.md#node-21) | `SeargeOperatingMode` | 3 / 1 | `SRG_DATA_STREAM` |
| [Prompt Styles v2](docs-cn/ports-03.md#node-22) | `SeargePromptStyles` | 0 / 1 | `SRG_DATA_STREAM` |
| [Upscale Models Selector v2](docs-cn/ports-03.md#node-23) | `SeargeUpscaleModels` | 4 / 1 | `SRG_DATA_STREAM` |
| [Controlnet Adapter v2](docs-cn/ports-03.md#node-24) | `SeargeControlnetAdapterV2` | 9 / 2 | `SRG_DATA_STREAM` · `IMAGE` |
| [Image Adapter v2](docs-cn/ports-03.md#node-25) | `SeargeImageAdapterV2` | 0 / 4 | `SRG_DATA_STREAM` |
| [Prompt Adapter v2](docs-cn/ports-03.md#node-26) | `SeargePromptAdapterV2` | 0 / 7 | `SRG_DATA_STREAM` |
| [Text Input v2](docs-cn/ports-03.md#node-27) | `SeargeTextInputV2` | 1 / 0 | `SRG_PROMPT_TEXT` |
| [SDXL Base Prompt Encoder (Searge)](docs-cn/ports-03.md#node-28) | `SeargeSDXLBasePromptEncoder` | 11 / 0 | `CONDITIONING` |
| [SDXL Prompt Encoder (Searge)](docs-cn/ports-03.md#node-29) | `SeargeSDXLPromptEncoder` | 18 / 0 | `CONDITIONING` |
| [SDXL Refiner Prompt Encoder (Searge)](docs-cn/ports-03.md#node-30) | `SeargeSDXLRefinerPromptEncoder` | 7 / 0 | `CONDITIONING` |
| [Checkpoint Loader (Searge)](docs-cn/ports-04.md#node-31) | `SeargeCheckpointLoader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Lora Loader (Searge)](docs-cn/ports-04.md#node-32) | `SeargeLoraLoader` | 5 / 0 | `MODEL` · `CLIP` |
| [Save Image (Searge)](docs-cn/ports-04.md#node-33) | `SeargeImageSave` | 4 / 0 | 执行终点 |
| [Upscale Model Loader (Searge)](docs-cn/ports-04.md#node-34) | `SeargeUpscaleModelLoader` | 1 / 0 | `UPSCALE_MODEL` |
| [VAE Loader (Searge)](docs-cn/ports-04.md#node-35) | `SeargeVAELoader` | 1 / 0 | `VAE` |
| [Float Constant](docs-cn/ports-04.md#node-36) | `SeargeFloatConstant` | 1 / 0 | `FLOAT` |
| [Float Math](docs-cn/ports-04.md#node-37) | `SeargeFloatMath` | 4 / 0 | `FLOAT` |
| [Float Pair](docs-cn/ports-04.md#node-38) | `SeargeFloatPair` | 2 / 0 | `FLOAT` |
| [2-Way Muxer for Conditioning](docs-cn/ports-04.md#node-39) | `SeargeConditioningMuxer2` | 3 / 0 | `CONDITIONING` |
| [3-Way Muxer for Latents](docs-cn/ports-04.md#node-40) | `SeargeLatentMuxer3` | 4 / 0 | `LATENT` |
| [5-Way Muxer for Conditioning](docs-cn/ports-05.md#node-41) | `SeargeConditioningMuxer5` | 6 / 0 | `CONDITIONING` |
| [Enable / Disable](docs-cn/ports-05.md#node-42) | `SeargeEnablerInputs` | 1 / 0 | `ENABLE_STATE` |
| [Sampler Settings](docs-cn/ports-05.md#node-43) | `SeargeSamplerInputs` | 2 / 0 | `SAMPLER_NAME` · `SCHEDULER_NAME` |
| [Save Folder](docs-cn/ports-05.md#node-44) | `SeargeSaveFolderInputs` | 1 / 0 | `SAVE_FOLDER` |
| [Integer Constant](docs-cn/ports-05.md#node-45) | `SeargeIntegerConstant` | 1 / 0 | `INT` |
| [Integer Math](docs-cn/ports-05.md#node-46) | `SeargeIntegerMath` | 4 / 0 | `INT` |
| [Integer Pair](docs-cn/ports-05.md#node-47) | `SeargeIntegerPair` | 2 / 0 | `INT` |
| [Integer Scaler](docs-cn/ports-05.md#node-48) | `SeargeIntegerScaler` | 3 / 0 | `INT` |
| [Prompt combiner](docs-cn/ports-05.md#node-49) | `SeargePromptCombiner` | 3 / 0 | `STRING` |
| [Prompt text input](docs-cn/ports-05.md#node-50) | `SeargePromptText` | 1 / 0 | `STRING` |
| [Image2Image Sampler v1 (Searge)](docs-cn/ports-06.md#node-51) | `SeargeSDXLImage2ImageSampler` | 15 / 6 | `IMAGE` |
| [Image2Image Sampler v2 (Searge)](docs-cn/ports-06.md#node-52) | `SeargeSDXLImage2ImageSampler2` | 15 / 6 | `IMAGE` |
| [SDXL Sampler v1 (Searge)](docs-cn/ports-06.md#node-53) | `SeargeSDXLSampler` | 14 / 0 | `LATENT` |
| [SDXL Sampler v2 (Searge)](docs-cn/ports-06.md#node-54) | `SeargeSDXLSampler2` | 14 / 3 | `LATENT` |
| [SDXL Sampler v3 (Searge)](docs-cn/ports-06.md#node-55) | `SeargeSDXLSamplerV3` | 14 / 1 | `LATENT` |
| [Parameter Processor](docs-cn/ports-06.md#node-56) | `SeargeParameterProcessor` | 1 / 0 | `PARAMETERS` |
| [Style Preprocessor (wip)](docs-cn/ports-06.md#node-57) | `SeargeStylePreprocessor` | 3 / 0 | `PARAMETER_INPUTS` |
| [Flow Control Parameters](docs-cn/ports-06.md#node-58) | `SeargeGenerated1` | 1 / 0 | `PARAMETERS` · `INT` |
| [Advanced Parameters](docs-cn/ports-06.md#node-59) | `SeargeInput3` | 7 / 2 | `PARAMETER_INPUTS` |
| [Generation Parameters](docs-cn/ports-06.md#node-60) | `SeargeInput2` | 9 / 1 | `PARAMETER_INPUTS` |
| [HiResFix Parameters](docs-cn/ports-07.md#node-61) | `SeargeInput6` | 7 / 1 | `PARAMETER_INPUTS` |
| [Misc Parameters](docs-cn/ports-07.md#node-62) | `SeargeInput7` | 3 / 1 | `PARAMETER_INPUTS` |
| [Model Names](docs-cn/ports-07.md#node-63) | `SeargeInput4` | 6 / 1 | `MODEL_NAMES` |
| [Prompt Processing](docs-cn/ports-07.md#node-64) | `SeargeInput5` | 5 / 1 | `PARAMETER_INPUTS` |
| [Prompts](docs-cn/ports-07.md#node-65) | `SeargeInput1` | 5 / 3 | `PARAMETER_INPUTS` |
| [Advanced Parameters](docs-cn/ports-07.md#node-66) | `SeargeOutput3` | 1 / 0 | `PARAMETERS` · `FLOAT` · `INT` … |
| [Generation Parameters](docs-cn/ports-07.md#node-67) | `SeargeOutput2` | 1 / 0 | `PARAMETERS` · `INT` · `FLOAT` … |
| [HiResFix Parameters](docs-cn/ports-07.md#node-68) | `SeargeOutput6` | 1 / 0 | `PARAMETERS` · `INT` · `FLOAT` … |
| [Misc Parameters](docs-cn/ports-07.md#node-69) | `SeargeOutput7` | 1 / 0 | `PARAMETERS` · `FLOAT` |
| [Model Names](docs-cn/ports-07.md#node-70) | `SeargeOutput4` | 1 / 0 | `MODEL_NAMES` · `CHECKPOINT_NAME` · `VAE_NAME` … |
| [Prompt Processing](docs-cn/ports-08.md#node-71) | `SeargeOutput5` | 1 / 0 | `PARAMETERS` · `FLOAT` |
| [Prompts](docs-cn/ports-08.md#node-72) | `SeargeOutput1` | 1 / 0 | `PARAMETERS` · `STRING` · `IMAGE` … |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
