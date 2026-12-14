# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [HiResFix Parameters](#node-61) | `SeargeInput6` | 7 / 1 | `PARAMETER_INPUTS` |
| [Misc Parameters](#node-62) | `SeargeInput7` | 3 / 1 | `PARAMETER_INPUTS` |
| [Model Names](#node-63) | `SeargeInput4` | 6 / 1 | `MODEL_NAMES` |
| [Prompt Processing](#node-64) | `SeargeInput5` | 5 / 1 | `PARAMETER_INPUTS` |
| [Prompts](#node-65) | `SeargeInput1` | 5 / 3 | `PARAMETER_INPUTS` |
| [Advanced Parameters](#node-66) | `SeargeOutput3` | 1 / 0 | `PARAMETERS` · `FLOAT` · `INT` … |
| [Generation Parameters](#node-67) | `SeargeOutput2` | 1 / 0 | `PARAMETERS` · `INT` · `FLOAT` … |
| [HiResFix Parameters](#node-68) | `SeargeOutput6` | 1 / 0 | `PARAMETERS` · `INT` · `FLOAT` … |
| [Misc Parameters](#node-69) | `SeargeOutput7` | 1 / 0 | `PARAMETERS` · `FLOAT` |
| [Model Names](#node-70) | `SeargeOutput4` | 1 / 0 | `MODEL_NAMES` · `CHECKPOINT_NAME` · `VAE_NAME` … |

<a name="node-61"></a>

### HiResFix Parameters

工作流标识 `SeargeInput6`　·　菜单 `Searge/_deprecated_/UI/Inputs`

```mermaid
flowchart LR
    N["HiResFix Parameters"]
    A["hires_fix · COMBO<br/>hrf_steps · INT<br/>hrf_denoise · FLOAT<br/>hrf_upscale_factor · FLOAT<br/>另有 3 项"] -->|必填| N
    B["inputs · PARAMETER_INPUTS"] -->|可选| N
    N -->|输出| Z["inputs · PARAMETER_INPUTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hires_fix` | `COMBO` | 下拉选项 |
| 必填 | `hrf_steps` | `INT` | 0 ～ 100 |
| 必填 | `hrf_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `hrf_upscale_factor` | `FLOAT` | 0.25 ～ 4.0 |
| 必填 | `hrf_intensity` | `COMBO` | 下拉选项 |
| 必填 | `hrf_seed_offset` | `COMBO` | 下拉选项 |
| 必填 | `hrf_smoothness` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `inputs` | `PARAMETER_INPUTS` | — |
| 输出 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-62"></a>

### Misc Parameters

工作流标识 `SeargeInput7`　·　菜单 `Searge/_deprecated_/UI/Inputs`

```mermaid
flowchart LR
    N["Misc Parameters"]
    A["lora_strength · FLOAT<br/>operation_mode · COMBO<br/>prompt_style · COMBO"] -->|必填| N
    B["inputs · PARAMETER_INPUTS"] -->|可选| N
    N -->|输出| Z["inputs · PARAMETER_INPUTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `operation_mode` | `COMBO` | 下拉选项 |
| 必填 | `prompt_style` | `COMBO` | 下拉选项 |
| 可选 | `inputs` | `PARAMETER_INPUTS` | — |
| 输出 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-63"></a>

### Model Names

工作流标识 `SeargeInput4`　·　菜单 `Searge/_deprecated_/UI/Inputs`

```mermaid
flowchart LR
    N["Model Names"]
    A["base_model · COMBO<br/>refiner_model · COMBO<br/>vae_model · COMBO<br/>main_upscale_model · COMBO<br/>另有 2 项"] -->|必填| N
    B["model_settings · MODEL_SETTINGS"] -->|可选| N
    N -->|输出| Z["model_names · MODEL_NAMES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_model` | `COMBO` | 下拉选项 |
| 必填 | `refiner_model` | `COMBO` | 下拉选项 |
| 必填 | `vae_model` | `COMBO` | 下拉选项 |
| 必填 | `main_upscale_model` | `COMBO` | 下拉选项 |
| 必填 | `support_upscale_model` | `COMBO` | 下拉选项 |
| 必填 | `lora_model` | `COMBO` | 下拉选项 |
| 可选 | `model_settings` | `MODEL_SETTINGS` | — |
| 输出 1 | `model_names` | `MODEL_NAMES` | — |

<a name="node-64"></a>

### Prompt Processing

工作流标识 `SeargeInput5`　·　菜单 `Searge/_deprecated_/UI/Inputs`

```mermaid
flowchart LR
    N["Prompt Processing"]
    A["base_conditioning_scale · FLOAT<br/>refiner_conditioning_scale · FLOAT<br/>style_prompt_power · FLOAT<br/>negative_style_power · FLOAT<br/>另有 1 项"] -->|必填| N
    B["inputs · PARAMETER_INPUTS"] -->|可选| N
    N -->|输出| Z["inputs · PARAMETER_INPUTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_conditioning_scale` | `FLOAT` | 0.25 ～ 4.0 |
| 必填 | `refiner_conditioning_scale` | `FLOAT` | 0.25 ～ 4.0 |
| 必填 | `style_prompt_power` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `negative_style_power` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `style_template` | `COMBO` | 下拉选项 |
| 可选 | `inputs` | `PARAMETER_INPUTS` | — |
| 输出 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-65"></a>

### Prompts

工作流标识 `SeargeInput1`　·　菜单 `Searge/_deprecated_/UI/Inputs`

```mermaid
flowchart LR
    N["Prompts"]
    A["main_prompt · STRING<br/>secondary_prompt · STRING<br/>style_prompt · STRING<br/>negative_prompt · STRING<br/>另有 1 项"] -->|必填| N
    B["inputs · PARAMETER_INPUTS<br/>image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["inputs · PARAMETER_INPUTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `main_prompt` | `STRING` | 文本 |
| 必填 | `secondary_prompt` | `STRING` | 文本 |
| 必填 | `style_prompt` | `STRING` | 文本 |
| 必填 | `negative_prompt` | `STRING` | 文本 |
| 必填 | `negative_style` | `STRING` | 文本 |
| 可选 | `inputs` | `PARAMETER_INPUTS` | — |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-66"></a>

### Advanced Parameters

工作流标识 `SeargeOutput3`　·　菜单 `Searge/_deprecated_/UI/Outputs`

```mermaid
flowchart LR
    N["Advanced Parameters"]
    A["parameters · PARAMETERS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS<br/>denoise · FLOAT<br/>base_ratio · FLOAT<br/>refiner_strength · FLOAT<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `parameters` | `PARAMETERS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |
| 输出 2 | `denoise` | `FLOAT` | 浮点数 |
| 输出 3 | `base_ratio` | `FLOAT` | 浮点数 |
| 输出 4 | `refiner_strength` | `FLOAT` | 浮点数 |
| 输出 5 | `noise_offset` | `INT` | 整数 |
| 输出 6 | `precondition_steps` | `INT` | 整数 |
| 输出 7 | `batch_size` | `INT` | 整数 |
| 输出 8 | `upscale_resolution_factor` | `FLOAT` | 浮点数 |
| 输出 9 | `save_upscaled_image` | `ENABLE_STATE` | — |

<a name="node-67"></a>

### Generation Parameters

工作流标识 `SeargeOutput2`　·　菜单 `Searge/_deprecated_/UI/Outputs`

```mermaid
flowchart LR
    N["Generation Parameters"]
    A["parameters · PARAMETERS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS<br/>seed · INT<br/>image_width · INT<br/>image_height · INT<br/>另有 6 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `parameters` | `PARAMETERS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |
| 输出 2 | `seed` | `INT` | 整数 |
| 输出 3 | `image_width` | `INT` | 整数 |
| 输出 4 | `image_height` | `INT` | 整数 |
| 输出 5 | `steps` | `INT` | 整数 |
| 输出 6 | `cfg` | `FLOAT` | 浮点数 |
| 输出 7 | `sampler_name` | `SAMPLER_NAME` | — |
| 输出 8 | `scheduler` | `SCHEDULER_NAME` | — |
| 输出 9 | `save_image` | `ENABLE_STATE` | — |
| 输出 10 | `save_directory` | `SAVE_FOLDER` | — |

<a name="node-68"></a>

### HiResFix Parameters

工作流标识 `SeargeOutput6`　·　菜单 `Searge/_deprecated_/UI/Outputs`

```mermaid
flowchart LR
    N["HiResFix Parameters"]
    A["parameters · PARAMETERS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS<br/>hrf_steps · INT<br/>hrf_denoise · FLOAT<br/>hrf_upscale_factor · FLOAT<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `parameters` | `PARAMETERS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |
| 输出 2 | `hrf_steps` | `INT` | 整数 |
| 输出 3 | `hrf_denoise` | `FLOAT` | 浮点数 |
| 输出 4 | `hrf_upscale_factor` | `FLOAT` | 浮点数 |
| 输出 5 | `hrf_noise_offset` | `INT` | 整数 |
| 输出 6 | `hrf_seed` | `INT` | 整数 |
| 输出 7 | `hires_fix` | `ENABLE_STATE` | — |
| 输出 8 | `hrf_smoothness` | `FLOAT` | 浮点数 |

<a name="node-69"></a>

### Misc Parameters

工作流标识 `SeargeOutput7`　·　菜单 `Searge/_deprecated_/UI/Outputs`

```mermaid
flowchart LR
    N["Misc Parameters"]
    A["parameters · PARAMETERS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS<br/>lora_strength · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `parameters` | `PARAMETERS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |
| 输出 2 | `lora_strength` | `FLOAT` | 浮点数 |

<a name="node-70"></a>

### Model Names

工作流标识 `SeargeOutput4`　·　菜单 `Searge/_deprecated_/UI/Outputs`

```mermaid
flowchart LR
    N["Model Names"]
    A["model_names · MODEL_NAMES"] -->|必填| N
    N -->|输出| Z["model_names · MODEL_NAMES<br/>base_model · CHECKPOINT_NAME<br/>refiner_model · CHECKPOINT_NAME<br/>vae_model · VAE_NAME<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_names` | `MODEL_NAMES` | — |
| 输出 1 | `model_names` | `MODEL_NAMES` | — |
| 输出 2 | `base_model` | `CHECKPOINT_NAME` | — |
| 输出 3 | `refiner_model` | `CHECKPOINT_NAME` | — |
| 输出 4 | `vae_model` | `VAE_NAME` | — |
| 输出 5 | `main_upscale_model` | `UPSCALER_NAME` | — |
| 输出 6 | `support_upscale_model` | `UPSCALER_NAME` | — |
| 输出 7 | `lora_model` | `LORA_NAME` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
