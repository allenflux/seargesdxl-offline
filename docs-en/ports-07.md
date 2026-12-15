# SeargeSDXL · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `SeargeInput6` · Menu `Searge/_deprecated_/UI/Inputs`

![HiResFix Parameters · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hires_fix` | `COMBO` | Dropdown |
| Required | `hrf_steps` | `INT` | 0 to 100 |
| Required | `hrf_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `hrf_upscale_factor` | `FLOAT` | 0.25 to 4.0 |
| Required | `hrf_intensity` | `COMBO` | Dropdown |
| Required | `hrf_seed_offset` | `COMBO` | Dropdown |
| Required | `hrf_smoothness` | `FLOAT` | 0.0 to 1.0 |
| Optional | `inputs` | `PARAMETER_INPUTS` | — |
| Output 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-62"></a>

### Misc Parameters

Workflow ID `SeargeInput7` · Menu `Searge/_deprecated_/UI/Inputs`

![Misc Parameters · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `operation_mode` | `COMBO` | Dropdown |
| Required | `prompt_style` | `COMBO` | Dropdown |
| Optional | `inputs` | `PARAMETER_INPUTS` | — |
| Output 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-63"></a>

### Model Names

Workflow ID `SeargeInput4` · Menu `Searge/_deprecated_/UI/Inputs`

![Model Names · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_model` | `COMBO` | Dropdown |
| Required | `refiner_model` | `COMBO` | Dropdown |
| Required | `vae_model` | `COMBO` | Dropdown |
| Required | `main_upscale_model` | `COMBO` | Dropdown |
| Required | `support_upscale_model` | `COMBO` | Dropdown |
| Required | `lora_model` | `COMBO` | Dropdown |
| Optional | `model_settings` | `MODEL_SETTINGS` | — |
| Output 1 | `model_names` | `MODEL_NAMES` | — |

<a name="node-64"></a>

### Prompt Processing

Workflow ID `SeargeInput5` · Menu `Searge/_deprecated_/UI/Inputs`

![Prompt Processing · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_conditioning_scale` | `FLOAT` | 0.25 to 4.0 |
| Required | `refiner_conditioning_scale` | `FLOAT` | 0.25 to 4.0 |
| Required | `style_prompt_power` | `FLOAT` | 0.0 to 1.0 |
| Required | `negative_style_power` | `FLOAT` | 0.0 to 1.0 |
| Required | `style_template` | `COMBO` | Dropdown |
| Optional | `inputs` | `PARAMETER_INPUTS` | — |
| Output 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-65"></a>

### Prompts

Workflow ID `SeargeInput1` · Menu `Searge/_deprecated_/UI/Inputs`

![Prompts · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `main_prompt` | `STRING` | Text |
| Required | `secondary_prompt` | `STRING` | Text |
| Required | `style_prompt` | `STRING` | Text |
| Required | `negative_prompt` | `STRING` | Text |
| Required | `negative_style` | `STRING` | Text |
| Optional | `inputs` | `PARAMETER_INPUTS` | — |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-66"></a>

### Advanced Parameters

Workflow ID `SeargeOutput3` · Menu `Searge/_deprecated_/UI/Outputs`

![Advanced Parameters · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `parameters` | `PARAMETERS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |
| Output 2 | `denoise` | `FLOAT` | Float |
| Output 3 | `base_ratio` | `FLOAT` | Float |
| Output 4 | `refiner_strength` | `FLOAT` | Float |
| Output 5 | `noise_offset` | `INT` | Integer |
| Output 6 | `precondition_steps` | `INT` | Integer |
| Output 7 | `batch_size` | `INT` | Integer |
| Output 8 | `upscale_resolution_factor` | `FLOAT` | Float |
| Output 9 | `save_upscaled_image` | `ENABLE_STATE` | — |

<a name="node-67"></a>

### Generation Parameters

Workflow ID `SeargeOutput2` · Menu `Searge/_deprecated_/UI/Outputs`

![Generation Parameters · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `parameters` | `PARAMETERS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |
| Output 2 | `seed` | `INT` | Integer |
| Output 3 | `image_width` | `INT` | Integer |
| Output 4 | `image_height` | `INT` | Integer |
| Output 5 | `steps` | `INT` | Integer |
| Output 6 | `cfg` | `FLOAT` | Float |
| Output 7 | `sampler_name` | `SAMPLER_NAME` | — |
| Output 8 | `scheduler` | `SCHEDULER_NAME` | — |
| Output 9 | `save_image` | `ENABLE_STATE` | — |
| Output 10 | `save_directory` | `SAVE_FOLDER` | — |

<a name="node-68"></a>

### HiResFix Parameters

Workflow ID `SeargeOutput6` · Menu `Searge/_deprecated_/UI/Outputs`

![HiResFix Parameters · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `parameters` | `PARAMETERS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |
| Output 2 | `hrf_steps` | `INT` | Integer |
| Output 3 | `hrf_denoise` | `FLOAT` | Float |
| Output 4 | `hrf_upscale_factor` | `FLOAT` | Float |
| Output 5 | `hrf_noise_offset` | `INT` | Integer |
| Output 6 | `hrf_seed` | `INT` | Integer |
| Output 7 | `hires_fix` | `ENABLE_STATE` | — |
| Output 8 | `hrf_smoothness` | `FLOAT` | Float |

<a name="node-69"></a>

### Misc Parameters

Workflow ID `SeargeOutput7` · Menu `Searge/_deprecated_/UI/Outputs`

![Misc Parameters · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `parameters` | `PARAMETERS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |
| Output 2 | `lora_strength` | `FLOAT` | Float |

<a name="node-70"></a>

### Model Names

Workflow ID `SeargeOutput4` · Menu `Searge/_deprecated_/UI/Outputs`

![Model Names · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_names` | `MODEL_NAMES` | — |
| Output 1 | `model_names` | `MODEL_NAMES` | — |
| Output 2 | `base_model` | `CHECKPOINT_NAME` | — |
| Output 3 | `refiner_model` | `CHECKPOINT_NAME` | — |
| Output 4 | `vae_model` | `VAE_NAME` | — |
| Output 5 | `main_upscale_model` | `UPSCALER_NAME` | — |
| Output 6 | `support_upscale_model` | `UPSCALER_NAME` | — |
| Output 7 | `lora_model` | `LORA_NAME` | — |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
