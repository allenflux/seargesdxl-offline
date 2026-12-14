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

```mermaid
flowchart LR
    N["Checkpoint Loader (Searge)"]
    A["ckpt_name · CHECKPOINT_NAME"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `CHECKPOINT_NAME` | — |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-32"></a>

### Lora Loader (Searge)

工作流标识 `SeargeLoraLoader`　·　菜单 `Searge/_deprecated_/Files`

```mermaid
flowchart LR
    N["Lora Loader (Searge)"]
    A["model · MODEL<br/>clip · CLIP<br/>lora_name · LORA_NAME<br/>strength_model · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Save Image (Searge)"]
    A["images · IMAGE<br/>filename_prefix · STRING<br/>state · ENABLE_STATE<br/>save_to · SAVE_FOLDER"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Upscale Model Loader (Searge)"]
    A["upscaler_name · UPSCALER_NAME"] -->|必填| N
    N -->|输出| Z["UPSCALE_MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscaler_name` | `UPSCALER_NAME` | — |
| 输出 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |

<a name="node-35"></a>

### VAE Loader (Searge)

工作流标识 `SeargeVAELoader`　·　菜单 `Searge/_deprecated_/Files`

```mermaid
flowchart LR
    N["VAE Loader (Searge)"]
    A["vae_name · VAE_NAME"] -->|必填| N
    N -->|输出| Z["VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae_name` | `VAE_NAME` | — |
| 输出 1 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-36"></a>

### Float Constant

工作流标识 `SeargeFloatConstant`　·　菜单 `Searge/_deprecated_/Floats`

```mermaid
flowchart LR
    N["Float Constant"]
    A["value · FLOAT"] -->|必填| N
    N -->|输出| Z["value · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `value` | `FLOAT` | 浮点数 |

<a name="node-37"></a>

### Float Math

工作流标识 `SeargeFloatMath`　·　菜单 `Searge/_deprecated_/Floats`

```mermaid
flowchart LR
    N["Float Math"]
    A["op · COMBO<br/>a · FLOAT<br/>b · FLOAT<br/>c · FLOAT"] -->|必填| N
    N -->|输出| Z["result · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Float Pair"]
    A["value1 · FLOAT<br/>value2 · FLOAT"] -->|必填| N
    N -->|输出| Z["value 1 · FLOAT<br/>value 2 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value1` | `FLOAT` | 浮点数 |
| 必填 | `value2` | `FLOAT` | 浮点数 |
| 输出 1 | `value 1` | `FLOAT` | 浮点数 |
| 输出 2 | `value 2` | `FLOAT` | 浮点数 |

<a name="node-39"></a>

### 2-Way Muxer for Conditioning

工作流标识 `SeargeConditioningMuxer2`　·　菜单 `Searge/_deprecated_/FlowControl`

```mermaid
flowchart LR
    N["2-Way Muxer for Conditioning"]
    A["input0 · CONDITIONING<br/>input1 · CONDITIONING<br/>input_selector · INT"] -->|必填| N
    N -->|输出| Z["output · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input0` | `CONDITIONING` | 条件数据 |
| 必填 | `input1` | `CONDITIONING` | 条件数据 |
| 必填 | `input_selector` | `INT` | 0 ～ 1 |
| 输出 1 | `output` | `CONDITIONING` | 条件数据 |

<a name="node-40"></a>

### 3-Way Muxer for Latents

工作流标识 `SeargeLatentMuxer3`　·　菜单 `Searge/_deprecated_/FlowControl`

```mermaid
flowchart LR
    N["3-Way Muxer for Latents"]
    A["input0 · LATENT<br/>input1 · LATENT<br/>input2 · LATENT<br/>input_selector · INT"] -->|必填| N
    N -->|输出| Z["output · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input0` | `LATENT` | 潜空间样本 |
| 必填 | `input1` | `LATENT` | 潜空间样本 |
| 必填 | `input2` | `LATENT` | 潜空间样本 |
| 必填 | `input_selector` | `INT` | 0 ～ 2 |
| 输出 1 | `output` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
