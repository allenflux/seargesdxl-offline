# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image2Image Sampler v1 (Searge)](#node-51) | `SeargeSDXLImage2ImageSampler` | 15 / 6 | `IMAGE` |
| [Image2Image Sampler v2 (Searge)](#node-52) | `SeargeSDXLImage2ImageSampler2` | 15 / 6 | `IMAGE` |
| [SDXL Sampler v1 (Searge)](#node-53) | `SeargeSDXLSampler` | 14 / 0 | `LATENT` |
| [SDXL Sampler v2 (Searge)](#node-54) | `SeargeSDXLSampler2` | 14 / 3 | `LATENT` |
| [SDXL Sampler v3 (Searge)](#node-55) | `SeargeSDXLSamplerV3` | 14 / 1 | `LATENT` |
| [Parameter Processor](#node-56) | `SeargeParameterProcessor` | 1 / 0 | `PARAMETERS` |
| [Style Preprocessor (wip)](#node-57) | `SeargeStylePreprocessor` | 3 / 0 | `PARAMETER_INPUTS` |
| [Flow Control Parameters](#node-58) | `SeargeGenerated1` | 1 / 0 | `PARAMETERS` · `INT` |
| [Advanced Parameters](#node-59) | `SeargeInput3` | 7 / 2 | `PARAMETER_INPUTS` |
| [Generation Parameters](#node-60) | `SeargeInput2` | 9 / 1 | `PARAMETER_INPUTS` |

<a name="node-51"></a>

### Image2Image Sampler v1 (Searge)

工作流标识 `SeargeSDXLImage2ImageSampler`　·　菜单 `Searge/_deprecated_/Sampling`

```mermaid
flowchart LR
    N["Image2Image Sampler v1 (Searge)"]
    A["base_model · MODEL<br/>base_positive · CONDITIONING<br/>base_negative · CONDITIONING<br/>refiner_model · MODEL<br/>另有 11 项"] -->|必填| N
    B["upscale_model · UPSCALE_MODEL<br/>scaled_width · INT<br/>scaled_height · INT<br/>noise_offset · INT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_model` | `MODEL` | 扩散模型 |
| 必填 | `base_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `base_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_model` | `MODEL` | 扩散模型 |
| 必填 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 0 ～ 200 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `sampler_name` | `SAMPLER_NAME` | — |
| 必填 | `scheduler` | `SCHEDULER_NAME` | — |
| 必填 | `base_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `upscale_model` | `UPSCALE_MODEL` | — |
| 可选 | `scaled_width` | `INT` | 0 ～ 16384 |
| 可选 | `scaled_height` | `INT` | 0 ～ 16384 |
| 可选 | `noise_offset` | `INT` | 0 ～ 1 |
| 可选 | `refiner_strength` | `FLOAT` | 0.1 ～ 1.0 |
| 可选 | `softness` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-52"></a>

### Image2Image Sampler v2 (Searge)

工作流标识 `SeargeSDXLImage2ImageSampler2`　·　菜单 `Searge/_deprecated_/Sampling`

```mermaid
flowchart LR
    N["Image2Image Sampler v2 (Searge)"]
    A["base_model · MODEL<br/>base_positive · CONDITIONING<br/>base_negative · CONDITIONING<br/>refiner_model · MODEL<br/>另有 11 项"] -->|必填| N
    B["upscale_model · UPSCALE_MODEL<br/>scaled_width · INT<br/>scaled_height · INT<br/>noise_offset · INT<br/>另有 2 项"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_model` | `MODEL` | 扩散模型 |
| 必填 | `base_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `base_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_model` | `MODEL` | 扩散模型 |
| 必填 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 0 ～ 200 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `sampler_name` | `SAMPLER_NAME` | — |
| 必填 | `scheduler` | `SCHEDULER_NAME` | — |
| 必填 | `base_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `upscale_model` | `UPSCALE_MODEL` | — |
| 可选 | `scaled_width` | `INT` | 0 ～ 16384 |
| 可选 | `scaled_height` | `INT` | 0 ～ 16384 |
| 可选 | `noise_offset` | `INT` | 0 ～ 1 |
| 可选 | `refiner_strength` | `FLOAT` | 0.1 ～ 1.0 |
| 可选 | `softness` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-53"></a>

### SDXL Sampler v1 (Searge)

工作流标识 `SeargeSDXLSampler`　·　菜单 `Searge/_deprecated_/Sampling`

```mermaid
flowchart LR
    N["SDXL Sampler v1 (Searge)"]
    A["base_model · MODEL<br/>base_positive · CONDITIONING<br/>base_negative · CONDITIONING<br/>refiner_model · MODEL<br/>另有 10 项"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_model` | `MODEL` | 扩散模型 |
| 必填 | `base_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `base_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_model` | `MODEL` | 扩散模型 |
| 必填 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 1000 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `base_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-54"></a>

### SDXL Sampler v2 (Searge)

工作流标识 `SeargeSDXLSampler2`　·　菜单 `Searge/_deprecated_/Sampling`

```mermaid
flowchart LR
    N["SDXL Sampler v2 (Searge)"]
    A["base_model · MODEL<br/>base_positive · CONDITIONING<br/>base_negative · CONDITIONING<br/>refiner_model · MODEL<br/>另有 10 项"] -->|必填| N
    B["refiner_prep_steps · INT<br/>noise_offset · INT<br/>refiner_strength · FLOAT"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_model` | `MODEL` | 扩散模型 |
| 必填 | `base_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `base_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_model` | `MODEL` | 扩散模型 |
| 必填 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 200 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `sampler_name` | `SAMPLER_NAME` | — |
| 必填 | `scheduler` | `SCHEDULER_NAME` | — |
| 必填 | `base_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `refiner_prep_steps` | `INT` | 0 ～ 10 |
| 可选 | `noise_offset` | `INT` | 0 ～ 1 |
| 可选 | `refiner_strength` | `FLOAT` | 0.01 ～ 1.0 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-55"></a>

### SDXL Sampler v3 (Searge)

工作流标识 `SeargeSDXLSamplerV3`　·　菜单 `Searge/_deprecated_/Sampling`

```mermaid
flowchart LR
    N["SDXL Sampler v3 (Searge)"]
    A["base_model · MODEL<br/>base_positive · CONDITIONING<br/>base_negative · CONDITIONING<br/>refiner_model · MODEL<br/>另有 10 项"] -->|必填| N
    B["refiner_prep_steps · INT"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_model` | `MODEL` | 扩散模型 |
| 必填 | `base_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `base_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_model` | `MODEL` | 扩散模型 |
| 必填 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 必填 | `refiner_negative` | `CONDITIONING` | 条件数据 |
| 必填 | `latent_image` | `LATENT` | 潜空间样本 |
| 必填 | `noise_seed` | `INT` | 整数 |
| 必填 | `steps` | `INT` | 1 ～ 200 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `sampler_name` | `SAMPLER_NAME` | — |
| 必填 | `scheduler` | `SCHEDULER_NAME` | — |
| 必填 | `base_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `refiner_prep_steps` | `INT` | 0 ～ 10 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-56"></a>

### Parameter Processor

工作流标识 `SeargeParameterProcessor`　·　菜单 `Searge/_deprecated_/UI`

```mermaid
flowchart LR
    N["Parameter Processor"]
    A["inputs · PARAMETER_INPUTS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputs` | `PARAMETER_INPUTS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |

<a name="node-57"></a>

### Style Preprocessor (wip)

工作流标识 `SeargeStylePreprocessor`　·　菜单 `Searge/_deprecated_/UI`

```mermaid
flowchart LR
    N["Style Preprocessor (wip)"]
    A["inputs · PARAMETER_INPUTS<br/>active_style_name · STRING<br/>style_definitions · STRING"] -->|必填| N
    N -->|输出| Z["inputs · PARAMETER_INPUTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputs` | `PARAMETER_INPUTS` | — |
| 必填 | `active_style_name` | `STRING` | 文本 |
| 必填 | `style_definitions` | `STRING` | 文本 |
| 输出 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-58"></a>

### Flow Control Parameters

工作流标识 `SeargeGenerated1`　·　菜单 `Searge/_deprecated_/UI/Generated`

```mermaid
flowchart LR
    N["Flow Control Parameters"]
    A["parameters · PARAMETERS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS<br/>operation_selector · INT<br/>prompt_style_selector · INT<br/>prompt_style_group · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `parameters` | `PARAMETERS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |
| 输出 2 | `operation_selector` | `INT` | 整数 |
| 输出 3 | `prompt_style_selector` | `INT` | 整数 |
| 输出 4 | `prompt_style_group` | `INT` | 整数 |

<a name="node-59"></a>

### Advanced Parameters

工作流标识 `SeargeInput3`　·　菜单 `Searge/_deprecated_/UI/Inputs`

```mermaid
flowchart LR
    N["Advanced Parameters"]
    A["base_ratio · FLOAT<br/>refiner_strength · FLOAT<br/>refiner_intensity · COMBO<br/>precondition_steps · INT<br/>另有 3 项"] -->|必填| N
    B["inputs · PARAMETER_INPUTS<br/>denoise · FLOAT"] -->|可选| N
    N -->|输出| Z["inputs · PARAMETER_INPUTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `refiner_strength` | `FLOAT` | 0.1 ～ 1.0 |
| 必填 | `refiner_intensity` | `COMBO` | 下拉选项 |
| 必填 | `precondition_steps` | `INT` | 0 ～ 10 |
| 必填 | `batch_size` | `INT` | 1 ～ 4 |
| 必填 | `upscale_resolution_factor` | `FLOAT` | 0.25 ～ 4.0 |
| 必填 | `save_upscaled_image` | `COMBO` | 下拉选项 |
| 可选 | `inputs` | `PARAMETER_INPUTS` | — |
| 可选 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-60"></a>

### Generation Parameters

工作流标识 `SeargeInput2`　·　菜单 `Searge/_deprecated_/UI/Inputs`

```mermaid
flowchart LR
    N["Generation Parameters"]
    A["seed · INT<br/>image_width · INT<br/>image_height · INT<br/>steps · INT<br/>另有 5 项"] -->|必填| N
    B["inputs · PARAMETER_INPUTS"] -->|可选| N
    N -->|输出| Z["inputs · PARAMETER_INPUTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `image_width` | `INT` | 0 ～ 16384 |
| 必填 | `image_height` | `INT` | 0 ～ 16384 |
| 必填 | `steps` | `INT` | 0 ～ 200 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `save_image` | `COMBO` | 下拉选项 |
| 必填 | `save_directory` | `COMBO` | 下拉选项 |
| 可选 | `inputs` | `PARAMETER_INPUTS` | — |
| 输出 1 | `inputs` | `PARAMETER_INPUTS` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
