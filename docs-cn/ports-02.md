# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Conditioning Parameters v2](#node-11) | `SeargeConditioningParameters` | 9 / 1 | `SRG_DATA_STREAM` |
| [Controlnet Models Selector v2](#node-12) | `SeargeControlnetModels` | 6 / 1 | `SRG_DATA_STREAM` |
| [Custom Prompt Mode v2](#node-13) | `SeargeCustomPromptMode` | 0 / 1 | `SRG_DATA_STREAM` |
| [FreeU v2](#node-14) | `SeargeFreeU` | 6 / 1 | `SRG_DATA_STREAM` |
| [Generation Parameters v2](#node-15) | `SeargeGenerationParameters` | 10 / 1 | `SRG_DATA_STREAM` |
| [High Resolution v2](#node-16) | `SeargeHighResolution` | 9 / 1 | `SRG_DATA_STREAM` |
| [Image Saving v2](#node-17) | `SeargeImageSaving` | 11 / 1 | `SRG_DATA_STREAM` |
| [Image to Image and Inpainting v2](#node-18) | `SeargeImage2ImageAndInpainting` | 3 / 1 | `SRG_DATA_STREAM` |
| [Lora Selector v2](#node-19) | `SeargeLoras` | 10 / 1 | `SRG_DATA_STREAM` |
| [Model Selector v2](#node-20) | `SeargeModelSelector` | 3 / 1 | `SRG_DATA_STREAM` |

<a name="node-11"></a>

### Conditioning Parameters v2

工作流标识 `SeargeConditioningParameters`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Conditioning Parameters v2"]
    A["base_conditioning_scale · FLOAT<br/>refiner_conditioning_scale · FLOAT<br/>target_conditioning_scale · FLOAT<br/>positive_conditioning_scale · FLOAT<br/>另有 5 项"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_conditioning_scale` | `FLOAT` | 0.5 ～ 4.0 |
| 必填 | `refiner_conditioning_scale` | `FLOAT` | 0.5 ～ 4.0 |
| 必填 | `target_conditioning_scale` | `FLOAT` | 0.5 ～ 4.0 |
| 必填 | `positive_conditioning_scale` | `FLOAT` | 0.25 ～ 2.0 |
| 必填 | `negative_conditioning_scale` | `FLOAT` | 0.25 ～ 2.0 |
| 必填 | `positive_aesthetic_score` | `FLOAT` | 0.5 ～ 10.0 |
| 必填 | `negative_aesthetic_score` | `FLOAT` | 0.5 ～ 10.0 |
| 必填 | `precondition_mode` | `COMBO` | 下拉选项 |
| 必填 | `precondition_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-12"></a>

### Controlnet Models Selector v2

工作流标识 `SeargeControlnetModels`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Controlnet Models Selector v2"]
    A["clip_vision · COMBO<br/>canny_checkpoint · COMBO<br/>depth_checkpoint · COMBO<br/>recolor_checkpoint · COMBO<br/>另有 2 项"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_vision` | `COMBO` | 下拉选项 |
| 必填 | `canny_checkpoint` | `COMBO` | 下拉选项 |
| 必填 | `depth_checkpoint` | `COMBO` | 下拉选项 |
| 必填 | `recolor_checkpoint` | `COMBO` | 下拉选项 |
| 必填 | `sketch_checkpoint` | `COMBO` | 下拉选项 |
| 必填 | `custom_checkpoint` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-13"></a>

### Custom Prompt Mode v2

工作流标识 `SeargeCustomPromptMode`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Custom Prompt Mode v2"]
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-14"></a>

### FreeU v2

工作流标识 `SeargeFreeU`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["FreeU v2"]
    A["freeu_mode · COMBO<br/>b1 · FLOAT<br/>b2 · FLOAT<br/>s1 · FLOAT<br/>另有 2 项"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `freeu_mode` | `COMBO` | 下拉选项 |
| 必填 | `b1` | `FLOAT` | 1.0 ～ 1.4 |
| 必填 | `b2` | `FLOAT` | 1.2 ～ 1.6 |
| 必填 | `s1` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `s2` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `freeu_version` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-15"></a>

### Generation Parameters v2

工作流标识 `SeargeGenerationParameters`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Generation Parameters v2"]
    A["seed · INT<br/>image_size_preset · COMBO<br/>image_width · INT<br/>image_height · INT<br/>另有 6 项"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `image_size_preset` | `COMBO` | 下拉选项 |
| 必填 | `image_width` | `INT` | 0 ～ 16384 |
| 必填 | `image_height` | `INT` | 0 ～ 16384 |
| 必填 | `steps` | `INT` | 1 ～ 200 |
| 必填 | `cfg` | `FLOAT` | 0.5 ～ 30.0 |
| 必填 | `sampler_preset` | `COMBO` | 下拉选项 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `base_vs_refiner_ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-16"></a>

### High Resolution v2

工作流标识 `SeargeHighResolution`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["High Resolution v2"]
    A["hires_mode · COMBO<br/>hires_scale · COMBO<br/>hires_denoise · FLOAT<br/>hires_softness · FLOAT<br/>另有 5 项"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `hires_mode` | `COMBO` | 下拉选项 |
| 必填 | `hires_scale` | `COMBO` | 下拉选项 |
| 必填 | `hires_denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `hires_softness` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `hires_detail_boost` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `hires_contrast_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `hires_saturation_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `hires_latent_detailer` | `COMBO` | 下拉选项 |
| 必填 | `final_upscale_size` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-17"></a>

### Image Saving v2

工作流标识 `SeargeImageSaving`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Image Saving v2"]
    A["save_parameters_file · BOOLEAN<br/>save_folder · COMBO<br/>save_generated_image · BOOLEAN<br/>embed_workflow_in_generated · BOOLEAN<br/>另有 7 项"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `save_parameters_file` | `BOOLEAN` | 布尔值 |
| 必填 | `save_folder` | `COMBO` | 下拉选项 |
| 必填 | `save_generated_image` | `BOOLEAN` | 布尔值 |
| 必填 | `embed_workflow_in_generated` | `BOOLEAN` | 布尔值 |
| 必填 | `generated_image_name` | `STRING` | 文本 |
| 必填 | `save_high_res_image` | `BOOLEAN` | 布尔值 |
| 必填 | `embed_workflow_in_high_res` | `BOOLEAN` | 布尔值 |
| 必填 | `high_res_image_name` | `STRING` | 文本 |
| 必填 | `save_upscaled_image` | `BOOLEAN` | 布尔值 |
| 必填 | `embed_workflow_in_upscaled` | `BOOLEAN` | 布尔值 |
| 必填 | `upscaled_image_name` | `STRING` | 文本 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-18"></a>

### Image to Image and Inpainting v2

工作流标识 `SeargeImage2ImageAndInpainting`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Image to Image and Inpainting v2"]
    A["denoise · FLOAT<br/>inpaint_mask_blur · INT<br/>inpaint_mask_mode · COMBO"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `denoise` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `inpaint_mask_blur` | `INT` | 0 ～ 24 |
| 必填 | `inpaint_mask_mode` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-19"></a>

### Lora Selector v2

工作流标识 `SeargeLoras`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Lora Selector v2"]
    A["lora_1 · COMBO<br/>lora_1_strength · FLOAT<br/>lora_2 · COMBO<br/>lora_2_strength · FLOAT<br/>另有 6 项"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_1` | `COMBO` | 下拉选项 |
| 必填 | `lora_1_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_2` | `COMBO` | 下拉选项 |
| 必填 | `lora_2_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_3` | `COMBO` | 下拉选项 |
| 必填 | `lora_3_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_4` | `COMBO` | 下拉选项 |
| 必填 | `lora_4_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_5` | `COMBO` | 下拉选项 |
| 必填 | `lora_5_strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-20"></a>

### Model Selector v2

工作流标识 `SeargeModelSelector`　·　菜单 `Searge/UI/Inputs`

```mermaid
flowchart LR
    N["Model Selector v2"]
    A["base_checkpoint · COMBO<br/>refiner_checkpoint · COMBO<br/>vae_checkpoint · COMBO"] -->|必填| N
    B["data · SRG_DATA_STREAM"] -->|可选| N
    N -->|输出| Z["data · SRG_DATA_STREAM"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_checkpoint` | `COMBO` | 下拉选项 |
| 必填 | `refiner_checkpoint` | `COMBO` | 下拉选项 |
| 必填 | `vae_checkpoint` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
