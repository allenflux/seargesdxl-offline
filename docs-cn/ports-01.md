# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Debug Printer](#node-1) | `SeargeDebugPrinter` | 1 / 2 | `SRG_DATA_STREAM` |
| [Magic Box Pipeline Start](#node-2) | `SeargePipelineStart` | 1 / 2 | `SRG_DATA_STREAM` |
| [Magic Box Pipeline Terminator](#node-3) | `SeargePipelineTerminator` | 0 / 1 | 执行终点 |
| [Searge&#x27;s Magic Box for SDXL](#node-4) | `SeargeMagicBox` | 3 / 2 | `SRG_DATA_STREAM` · `SRG_STAGE_OUTPUT` |
| [After Upscaling](#node-5) | `SeargeCustomAfterUpscaling` | 1 / 0 | `IMAGE` |
| [After VAE Decode](#node-6) | `SeargeCustomAfterVaeDecode` | 1 / 0 | `IMAGE` |
| [SeargePreviewImage](#node-7) | `SeargePreviewImage` | 1 / 1 | `IMAGE` |
| [Separator](#node-8) | `SeargeSeparator` | 0 / 0 | 无输出端口 |
| [Advanced Parameters v2](#node-9) | `SeargeAdvancedParameters` | 6 / 1 | `SRG_DATA_STREAM` |
| [Condition Mixing v2](#node-10) | `SeargeConditionMixing` | 0 / 1 | `SRG_DATA_STREAM` |

<a name="node-1"></a>

### Debug Printer

工作流标识 `SeargeDebugPrinter`　·　菜单 `Searge/Debug`

![Debug Printer · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 可选 | `prefix` | `STRING` | 文本 |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

可作为工作流执行终点。

<a name="node-2"></a>

### Magic Box Pipeline Start

工作流标识 `SeargePipelineStart`　·　菜单 `Searge/Magic`

![Magic Box Pipeline Start · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `wf_version` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 可选 | `additional_data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

可作为工作流执行终点。

<a name="node-3"></a>

### Magic Box Pipeline Terminator

工作流标识 `SeargePipelineTerminator`　·　菜单 `Searge/Magic`

![Magic Box Pipeline Terminator · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `data` | `SRG_DATA_STREAM` | — |

可作为工作流执行终点。

<a name="node-4"></a>

### Searge&#x27;s Magic Box for SDXL

工作流标识 `SeargeMagicBox`　·　菜单 `Searge/Magic`

![Searge's Magic Box for SDXL · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `stage` | `COMBO` | 下拉选项 |
| 必填 | `input_from` | `COMBO` | 下拉选项 |
| 必填 | `output_to` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 可选 | `custom_input` | `SRG_STAGE_INPUT` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |
| 输出 2 | `custom_output` | `SRG_STAGE_OUTPUT` | — |

<a name="node-5"></a>

### After Upscaling

工作流标识 `SeargeCustomAfterUpscaling`　·　菜单 `Searge/Magic/Custom Stages`

![After Upscaling · 接线图](art/node-005.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `custom_output` | `SRG_STAGE_OUTPUT` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### After VAE Decode

工作流标识 `SeargeCustomAfterVaeDecode`　·　菜单 `Searge/Magic/Custom Stages`

![After VAE Decode · 接线图](art/node-006.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `custom_output` | `SRG_STAGE_OUTPUT` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-7"></a>

### SeargePreviewImage

工作流标识 `SeargePreviewImage`　·　菜单 `Searge/UI`

![SeargePreviewImage · 接线图](art/node-007.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `enabled` | `BOOLEAN` | 布尔值 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-8"></a>

### Separator

工作流标识 `SeargeSeparator`　·　菜单 `Searge/UI`

![Separator · 接线图](art/node-008.svg)

<a name="node-9"></a>

### Advanced Parameters v2

工作流标识 `SeargeAdvancedParameters`　·　菜单 `Searge/UI/Inputs`

![Advanced Parameters v2 · 接线图](art/node-009.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dynamic_cfg_method` | `COMBO` | 下拉选项 |
| 必填 | `dynamic_cfg_factor` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `refiner_detail_boost` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `contrast_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `saturation_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `latent_detailer` | `COMBO` | 下拉选项 |
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-10"></a>

### Condition Mixing v2

工作流标识 `SeargeConditionMixing`　·　菜单 `Searge/UI/Inputs`

![Condition Mixing v2 · 接线图](art/node-010.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `data` | `SRG_DATA_STREAM` | — |
| 输出 1 | `data` | `SRG_DATA_STREAM` | — |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
