# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Checkpoint Loader (Searge)](#node-31) | `SeargeCheckpointLoader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Lora Loader (Searge)](#node-32) | `SeargeLoraLoader` | 5 / 0 | `MODEL` · `CLIP` |
| [Save Image (Searge)](#node-33) | `SeargeImageSave` | 4 / 0 | 执行终点 |
| [Upscale Model Loader (Searge)](#node-34) | `SeargeUpscaleModelLoader` | 1 / 0 | `UPSCALE_MODEL` |
| [VAE Loader (Searge)](#node-35) | `SeargeVAELoader` | 1 / 0 | `VAE` |
| [Float Constant](#node-36) | `SeargeFloatConstant` | 1 / 0 | `FLOAT` |
| [Float Math](#node-37) | `SeargeFloatMath` | 4 / 0 | `FLOAT` |
| [Float Pair](#node-38) | `SeargeFloatPair` | 2 / 0 | `FLOAT` |
| [2-Way Muxer for Conditioning](#node-39) | `SeargeConditioningMuxer2` | 3 / 0 | `CONDITIONING` |
| [3-Way Muxer for Latents](#node-40) | `SeargeLatentMuxer3` | 4 / 0 | `LATENT` |

<a name="node-31"></a>

### Checkpoint Loader (Searge)

工作流标识 `SeargeCheckpointLoader`　·　菜单 `Searge/_deprecated_/Files`

![Checkpoint Loader (Searge) · 接线图](art/node-031.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `CHECKPOINT_NAME` | — |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-32"></a>

### Lora Loader (Searge)

工作流标识 `SeargeLoraLoader`　·　菜单 `Searge/_deprecated_/Files`

![Lora Loader (Searge) · 接线图](art/node-032.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `lora_name` | `LORA_NAME` | — |
| 必填 | `strength_model` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `strength_clip` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-33"></a>

### Save Image (Searge)

工作流标识 `SeargeImageSave`　·　菜单 `Searge/_deprecated_/Files`

![Save Image (Searge) · 接线图](art/node-033.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `state` | `ENABLE_STATE` | — |
| 必填 | `save_to` | `SAVE_FOLDER` | — |

可作为工作流执行终点。

<a name="node-34"></a>

### Upscale Model Loader (Searge)

工作流标识 `SeargeUpscaleModelLoader`　·　菜单 `Searge/_deprecated_/Files`

![Upscale Model Loader (Searge) · 接线图](art/node-034.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscaler_name` | `UPSCALER_NAME` | — |
| 输出 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |

<a name="node-35"></a>

### VAE Loader (Searge)

工作流标识 `SeargeVAELoader`　·　菜单 `Searge/_deprecated_/Files`

![VAE Loader (Searge) · 接线图](art/node-035.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae_name` | `VAE_NAME` | — |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-36"></a>

### Float Constant

工作流标识 `SeargeFloatConstant`　·　菜单 `Searge/_deprecated_/Floats`

![Float Constant · 接线图](art/node-036.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `value` | `FLOAT` | 浮点数 |

<a name="node-37"></a>

### Float Math

工作流标识 `SeargeFloatMath`　·　菜单 `Searge/_deprecated_/Floats`

![Float Math · 接线图](art/node-037.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `op` | `COMBO` | 下拉选项 |
| 必填 | `a` | `FLOAT` | 浮点数 |
| 必填 | `b` | `FLOAT` | 浮点数 |
| 必填 | `c` | `FLOAT` | 浮点数 |
| 输出 1 | `result` | `FLOAT` | 浮点数 |

<a name="node-38"></a>

### Float Pair

工作流标识 `SeargeFloatPair`　·　菜单 `Searge/_deprecated_/Floats`

![Float Pair · 接线图](art/node-038.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value1` | `FLOAT` | 浮点数 |
| 必填 | `value2` | `FLOAT` | 浮点数 |
| 输出 1 | `value 1` | `FLOAT` | 浮点数 |
| 输出 2 | `value 2` | `FLOAT` | 浮点数 |

<a name="node-39"></a>

### 2-Way Muxer for Conditioning

工作流标识 `SeargeConditioningMuxer2`　·　菜单 `Searge/_deprecated_/FlowControl`

![2-Way Muxer for Conditioning · 接线图](art/node-039.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input0` | `CONDITIONING` | 条件数据 |
| 必填 | `input1` | `CONDITIONING` | 条件数据 |
| 必填 | `input_selector` | `INT` | 0 ～ 1 |
| 输出 1 | `output` | `CONDITIONING` | 条件数据 |

<a name="node-40"></a>

### 3-Way Muxer for Latents

工作流标识 `SeargeLatentMuxer3`　·　菜单 `Searge/_deprecated_/FlowControl`

![3-Way Muxer for Latents · 接线图](art/node-040.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input0` | `LATENT` | 潜空间样本 |
| 必填 | `input1` | `LATENT` | 潜空间样本 |
| 必填 | `input2` | `LATENT` | 潜空间样本 |
| 必填 | `input_selector` | `INT` | 0 ～ 2 |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
