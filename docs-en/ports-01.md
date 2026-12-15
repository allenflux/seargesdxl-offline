# SeargeSDXL · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Debug Printer](#node-1) | `SeargeDebugPrinter` | 1 / 2 | `SRG_DATA_STREAM` |
| [Magic Box Pipeline Start](#node-2) | `SeargePipelineStart` | 1 / 2 | `SRG_DATA_STREAM` |
| [Magic Box Pipeline Terminator](#node-3) | `SeargePipelineTerminator` | 0 / 1 | Output node |
| [Searge&#x27;s Magic Box for SDXL](#node-4) | `SeargeMagicBox` | 3 / 2 | `SRG_DATA_STREAM` · `SRG_STAGE_OUTPUT` |
| [After Upscaling](#node-5) | `SeargeCustomAfterUpscaling` | 1 / 0 | `IMAGE` |
| [After VAE Decode](#node-6) | `SeargeCustomAfterVaeDecode` | 1 / 0 | `IMAGE` |
| [SeargePreviewImage](#node-7) | `SeargePreviewImage` | 1 / 1 | `IMAGE` |
| [Separator](#node-8) | `SeargeSeparator` | 0 / 0 | No outputs |
| [Advanced Parameters v2](#node-9) | `SeargeAdvancedParameters` | 6 / 1 | `SRG_DATA_STREAM` |
| [Condition Mixing v2](#node-10) | `SeargeConditionMixing` | 0 / 1 | `SRG_DATA_STREAM` |

<a name="node-1"></a>

### Debug Printer

Workflow ID `SeargeDebugPrinter` · Menu `Searge/Debug`

![Debug Printer · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Optional | `prefix` | `STRING` | Text |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

This node can serve as a workflow output.

<a name="node-2"></a>

### Magic Box Pipeline Start

Workflow ID `SeargePipelineStart` · Menu `Searge/Magic`

![Magic Box Pipeline Start · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `wf_version` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Optional | `additional_data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

This node can serve as a workflow output.

<a name="node-3"></a>

### Magic Box Pipeline Terminator

Workflow ID `SeargePipelineTerminator` · Menu `Searge/Magic`

![Magic Box Pipeline Terminator · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `data` | `SRG_DATA_STREAM` | — |

This node can serve as a workflow output.

<a name="node-4"></a>

### Searge&#x27;s Magic Box for SDXL

Workflow ID `SeargeMagicBox` · Menu `Searge/Magic`

![Searge's Magic Box for SDXL · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `stage` | `COMBO` | Dropdown |
| Required | `input_from` | `COMBO` | Dropdown |
| Required | `output_to` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Optional | `custom_input` | `SRG_STAGE_INPUT` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |
| Output 2 | `custom_output` | `SRG_STAGE_OUTPUT` | — |

<a name="node-5"></a>

### After Upscaling

Workflow ID `SeargeCustomAfterUpscaling` · Menu `Searge/Magic/Custom Stages`

![After Upscaling · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `custom_output` | `SRG_STAGE_OUTPUT` | — |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-6"></a>

### After VAE Decode

Workflow ID `SeargeCustomAfterVaeDecode` · Menu `Searge/Magic/Custom Stages`

![After VAE Decode · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `custom_output` | `SRG_STAGE_OUTPUT` | — |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-7"></a>

### SeargePreviewImage

Workflow ID `SeargePreviewImage` · Menu `Searge/UI`

![SeargePreviewImage · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `enabled` | `BOOLEAN` | Boolean |
| Optional | `images` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-8"></a>

### Separator

Workflow ID `SeargeSeparator` · Menu `Searge/UI`

![Separator · wiring diagram](../docs-cn/art/node-008.svg)

<a name="node-9"></a>

### Advanced Parameters v2

Workflow ID `SeargeAdvancedParameters` · Menu `Searge/UI/Inputs`

![Advanced Parameters v2 · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dynamic_cfg_method` | `COMBO` | Dropdown |
| Required | `dynamic_cfg_factor` | `FLOAT` | -1.0 to 1.0 |
| Required | `refiner_detail_boost` | `FLOAT` | 0.0 to 1.0 |
| Required | `contrast_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `saturation_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `latent_detailer` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-10"></a>

### Condition Mixing v2

Workflow ID `SeargeConditionMixing` · Menu `Searge/UI/Inputs`

![Condition Mixing v2 · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

[Node index](nodes.md) · [Next](ports-02.md)
