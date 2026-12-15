# SeargeSDXL · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `SeargeOperatingMode` · Menu `Searge/UI/Inputs`

![Operating Mode v2 · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `workflow_mode` | `COMBO` | Dropdown |
| Required | `prompting_mode` | `COMBO` | Dropdown |
| Required | `batch_size` | `INT` | 1 to 4 |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-22"></a>

### Prompt Styles v2

Workflow ID `SeargePromptStyles` · Menu `Searge/UI/Inputs`

![Prompt Styles v2 · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-23"></a>

### Upscale Models Selector v2

Workflow ID `SeargeUpscaleModels` · Menu `Searge/UI/Inputs`

![Upscale Models Selector v2 · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `detail_processor` | `COMBO` | Dropdown |
| Required | `high_res_upscaler` | `COMBO` | Dropdown |
| Required | `primary_upscaler` | `COMBO` | Dropdown |
| Required | `secondary_upscaler` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-24"></a>

### Controlnet Adapter v2

Workflow ID `SeargeControlnetAdapterV2` · Menu `Searge/UI/Prompting`

![Controlnet Adapter v2 · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `controlnet_mode` | `COMBO` | Dropdown |
| Required | `controlnet_preprocessor` | `BOOLEAN` | Boolean |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `low_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `high_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `noise_augmentation` | `FLOAT` | 0.0 to 1.0 |
| Required | `revision_enhancer` | `BOOLEAN` | Boolean |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Optional | `source_image` | `IMAGE` | Image batch |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |
| Output 2 | `preview` | `IMAGE` | Image batch |

<a name="node-25"></a>

### Image Adapter v2

Workflow ID `SeargeImageAdapterV2` · Menu `Searge/UI/Prompting`

![Image Adapter v2 · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Optional | `source_image` | `IMAGE` | Image batch |
| Optional | `image_mask` | `MASK` | Mask |
| Optional | `uploaded_mask` | `MASK` | Mask |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |
| Output 2 | `image_inputs` | `SRG_DATA_STREAM` | — |

<a name="node-26"></a>

### Prompt Adapter v2

Workflow ID `SeargePromptAdapterV2` · Menu `Searge/UI/Prompting`

![Prompt Adapter v2 · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Optional | `main_prompt` | `SRG_PROMPT_TEXT` | — |
| Optional | `secondary_prompt` | `SRG_PROMPT_TEXT` | — |
| Optional | `style_prompt` | `SRG_PROMPT_TEXT` | — |
| Optional | `negative_main_prompt` | `SRG_PROMPT_TEXT` | — |
| Optional | `negative_secondary_prompt` | `SRG_PROMPT_TEXT` | — |
| Optional | `negative_style_prompt` | `SRG_PROMPT_TEXT` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |
| Output 2 | `prompts` | `SRG_DATA_STREAM` | — |

<a name="node-27"></a>

### Text Input v2

Workflow ID `SeargeTextInputV2` · Menu `Searge/UI/Prompting`

![Text Input v2 · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Output 1 | `prompt_text` | `SRG_PROMPT_TEXT` | — |

<a name="node-28"></a>

### SDXL Base Prompt Encoder (Searge)

Workflow ID `SeargeSDXLBasePromptEncoder` · Menu `Searge/_deprecated_/ClipEncoding`

![SDXL Base Prompt Encoder (Searge) · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_clip` | `CLIP` | Text encoder |
| Required | `pos_g` | `STRING` | Text |
| Required | `pos_l` | `STRING` | Text |
| Required | `neg_g` | `STRING` | Text |
| Required | `neg_l` | `STRING` | Text |
| Required | `base_width` | `INT` | 0 to 16384 |
| Required | `base_height` | `INT` | 0 to 16384 |
| Required | `crop_w` | `INT` | 0 to 16384 |
| Required | `crop_h` | `INT` | 0 to 16384 |
| Required | `target_width` | `INT` | 0 to 16384 |
| Required | `target_height` | `INT` | 0 to 16384 |
| Output 1 | `base_positive` | `CONDITIONING` | Conditioning |
| Output 2 | `base_negative` | `CONDITIONING` | Conditioning |

<a name="node-29"></a>

### SDXL Prompt Encoder (Searge)

Workflow ID `SeargeSDXLPromptEncoder` · Menu `Searge/_deprecated_/ClipEncoding`

![SDXL Prompt Encoder (Searge) · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_clip` | `CLIP` | Text encoder |
| Required | `refiner_clip` | `CLIP` | Text encoder |
| Required | `pos_g` | `STRING` | Text |
| Required | `pos_l` | `STRING` | Text |
| Required | `pos_r` | `STRING` | Text |
| Required | `neg_g` | `STRING` | Text |
| Required | `neg_l` | `STRING` | Text |
| Required | `neg_r` | `STRING` | Text |
| Required | `base_width` | `INT` | 0 to 16384 |
| Required | `base_height` | `INT` | 0 to 16384 |
| Required | `crop_w` | `INT` | 0 to 16384 |
| Required | `crop_h` | `INT` | 0 to 16384 |
| Required | `target_width` | `INT` | 0 to 16384 |
| Required | `target_height` | `INT` | 0 to 16384 |
| Required | `pos_ascore` | `FLOAT` | 0.0 to 1000.0 |
| Required | `neg_ascore` | `FLOAT` | 0.0 to 1000.0 |
| Required | `refiner_width` | `INT` | 0 to 16384 |
| Required | `refiner_height` | `INT` | 0 to 16384 |
| Output 1 | `base_positive` | `CONDITIONING` | Conditioning |
| Output 2 | `base_negative` | `CONDITIONING` | Conditioning |
| Output 3 | `refiner_positive` | `CONDITIONING` | Conditioning |
| Output 4 | `refiner_negative` | `CONDITIONING` | Conditioning |

<a name="node-30"></a>

### SDXL Refiner Prompt Encoder (Searge)

Workflow ID `SeargeSDXLRefinerPromptEncoder` · Menu `Searge/_deprecated_/ClipEncoding`

![SDXL Refiner Prompt Encoder (Searge) · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `refiner_clip` | `CLIP` | Text encoder |
| Required | `pos_r` | `STRING` | Text |
| Required | `neg_r` | `STRING` | Text |
| Required | `pos_ascore` | `FLOAT` | 0.0 to 1000.0 |
| Required | `neg_ascore` | `FLOAT` | 0.0 to 1000.0 |
| Required | `refiner_width` | `INT` | 0 to 16384 |
| Required | `refiner_height` | `INT` | 0 to 16384 |
| Output 1 | `refiner_positive` | `CONDITIONING` | Conditioning |
| Output 2 | `refiner_negative` | `CONDITIONING` | Conditioning |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
