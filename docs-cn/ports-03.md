# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Operating Mode v2](#node-21) | `SeargeOperatingMode` | 3 / 1 | `SRG_DATA_STREAM` |
| [Prompt Styles v2](#node-22) | `SeargePromptStyles` | 0 / 1 | `SRG_DATA_STREAM` |
| [Upscale Models Selector v2](#node-23) | `SeargeUpscaleModels` | 4 / 1 | `SRG_DATA_STREAM` |
| [Controlnet Adapter v2](#node-24) | `SeargeControlnetAdapterV2` | 9 / 2 | `SRG_DATA_STREAM` · `IMAGE` |
| [Image Adapter v2](#node-25) | `SeargeImageAdapterV2` | 0 / 4 | `SRG_DATA_STREAM` |
| [Prompt Adapter v2](#node-26) | `SeargePromptAdapterV2` | 0 / 7 | `SRG_DATA_STREAM` |
| [Text Input v2](#node-27) | `SeargeTextInputV2` | 1 / 0 | `SRG_PROMPT_TEXT` |
| [SDXL Base Prompt Encoder (Searge)](#node-28) | `SeargeSDXLBasePromptEncoder` | 11 / 0 | `CONDITIONING` |
| [SDXL Prompt Encoder (Searge)](#node-29) | `SeargeSDXLPromptEncoder` | 18 / 0 | `CONDITIONING` |
| [SDXL Refiner Prompt Encoder (Searge)](#node-30) | `SeargeSDXLRefinerPromptEncoder` | 7 / 0 | `CONDITIONING` |

<a name="node-21"></a>

### Operating Mode v2

工作流标识 `SeargeOperatingMode`　·　菜单 `Searge/UI/Inputs`

![Operating Mode v2 · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `workflow_mode` | `COMBO` | 下拉选项 |
| 必填 | `prompting_mode` | `COMBO` | 下拉选项 |
| 必填 | `batch_size` | `INT` | 1 ～ 4 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-22"></a>

### Prompt Styles v2

工作流标识 `SeargePromptStyles`　·　菜单 `Searge/UI/Inputs`

![Prompt Styles v2 · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-23"></a>

### Upscale Models Selector v2

工作流标识 `SeargeUpscaleModels`　·　菜单 `Searge/UI/Inputs`

![Upscale Models Selector v2 · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `detail_processor` | `COMBO` | 下拉选项 |
| 必填 | `high_res_upscaler` | `COMBO` | 下拉选项 |
| 必填 | `primary_upscaler` | `COMBO` | 下拉选项 |
| 必填 | `secondary_upscaler` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-24"></a>

### Controlnet Adapter v2

工作流标识 `SeargeControlnetAdapterV2`　·　菜单 `Searge/UI/Prompting`

![Controlnet Adapter v2 · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `controlnet_mode` | `COMBO` | 下拉选项 |
| 必填 | `controlnet_preprocessor` | `BOOLEAN` | 布尔值 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `low_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `high_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `noise_augmentation` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `revision_enhancer` | `BOOLEAN` | 布尔值 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 可选 | `source_image` | `IMAGE` | 图像批次 |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |
| 输出 2 | `preview` | `IMAGE` | 图像批次 |

<a name="node-25"></a>

### Image Adapter v2

工作流标识 `SeargeImageAdapterV2`　·　菜单 `Searge/UI/Prompting`

![Image Adapter v2 · 接线图](art/node-025.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 可选 | `source_image` | `IMAGE` | 图像批次 |
| 可选 | `image_mask` | `MASK` | 遮罩 |
| 可选 | `uploaded_mask` | `MASK` | 遮罩 |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |
| 输出 2 | `image_inputs` | `SRG_DATA_STREAM` | — |

<a name="node-26"></a>

### Prompt Adapter v2

工作流标识 `SeargePromptAdapterV2`　·　菜单 `Searge/UI/Prompting`

![Prompt Adapter v2 · 接线图](art/node-026.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 可选 | `main_prompt` | `SRG_PROMPT_TEXT` | — |
| 可选 | `secondary_prompt` | `SRG_PROMPT_TEXT` | — |
| 可选 | `style_prompt` | `SRG_PROMPT_TEXT` | — |
| 可选 | `negative_main_prompt` | `SRG_PROMPT_TEXT` | — |
| 可选 | `negative_secondary_prompt` | `SRG_PROMPT_TEXT` | — |
| 可选 | `negative_style_prompt` | `SRG_PROMPT_TEXT` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |
| 输出 2 | `prompts` | `SRG_DATA_STREAM` | — |

<a name="node-27"></a>

### Text Input v2

工作流标识 `SeargeTextInputV2`　·　菜单 `Searge/UI/Prompting`

![Text Input v2 · 接线图](art/node-027.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 输出 1 | `prompt_text` | `SRG_PROMPT_TEXT` | — |

<a name="node-28"></a>

### SDXL Base Prompt Encoder (Searge)

工作流标识 `SeargeSDXLBasePromptEncoder`　·　菜单 `Searge/_deprecated_/ClipEncoding`

![SDXL Base Prompt Encoder (Searge) · 接线图](art/node-028.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_clip` | `CLIP` | 文本编码器 |
| 必填 | `pos_g` | `STRING` | 文本 |
| 必填 | `pos_l` | `STRING` | 文本 |
| 必填 | `neg_g` | `STRING` | 文本 |
| 必填 | `neg_l` | `STRING` | 文本 |
| 必填 | `base_width` | `INT` | 0 ～ 16384 |
| 必填 | `base_height` | `INT` | 0 ～ 16384 |
| 必填 | `crop_w` | `INT` | 0 ～ 16384 |
| 必填 | `crop_h` | `INT` | 0 ～ 16384 |
| 必填 | `target_width` | `INT` | 0 ～ 16384 |
| 必填 | `target_height` | `INT` | 0 ～ 16384 |
| 输出 1 | `base_positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `base_negative` | `CONDITIONING` | 条件数据 |

<a name="node-29"></a>

### SDXL Prompt Encoder (Searge)

工作流标识 `SeargeSDXLPromptEncoder`　·　菜单 `Searge/_deprecated_/ClipEncoding`

![SDXL Prompt Encoder (Searge) · 接线图](art/node-029.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `base_clip` | `CLIP` | 文本编码器 |
| 必填 | `refiner_clip` | `CLIP` | 文本编码器 |
| 必填 | `pos_g` | `STRING` | 文本 |
| 必填 | `pos_l` | `STRING` | 文本 |
| 必填 | `pos_r` | `STRING` | 文本 |
| 必填 | `neg_g` | `STRING` | 文本 |
| 必填 | `neg_l` | `STRING` | 文本 |
| 必填 | `neg_r` | `STRING` | 文本 |
| 必填 | `base_width` | `INT` | 0 ～ 16384 |
| 必填 | `base_height` | `INT` | 0 ～ 16384 |
| 必填 | `crop_w` | `INT` | 0 ～ 16384 |
| 必填 | `crop_h` | `INT` | 0 ～ 16384 |
| 必填 | `target_width` | `INT` | 0 ～ 16384 |
| 必填 | `target_height` | `INT` | 0 ～ 16384 |
| 必填 | `pos_ascore` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `neg_ascore` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `refiner_width` | `INT` | 0 ～ 16384 |
| 必填 | `refiner_height` | `INT` | 0 ～ 16384 |
| 输出 1 | `base_positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `base_negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 输出 4 | `refiner_negative` | `CONDITIONING` | 条件数据 |

<a name="node-30"></a>

### SDXL Refiner Prompt Encoder (Searge)

工作流标识 `SeargeSDXLRefinerPromptEncoder`　·　菜单 `Searge/_deprecated_/ClipEncoding`

![SDXL Refiner Prompt Encoder (Searge) · 接线图](art/node-030.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `refiner_clip` | `CLIP` | 文本编码器 |
| 必填 | `pos_r` | `STRING` | 文本 |
| 必填 | `neg_r` | `STRING` | 文本 |
| 必填 | `pos_ascore` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `neg_ascore` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `refiner_width` | `INT` | 0 ～ 16384 |
| 必填 | `refiner_height` | `INT` | 0 ～ 16384 |
| 输出 1 | `refiner_positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `refiner_negative` | `CONDITIONING` | 条件数据 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
