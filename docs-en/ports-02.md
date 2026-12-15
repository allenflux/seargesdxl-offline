# SeargeSDXL · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `SeargeConditioningParameters` · Menu `Searge/UI/Inputs`

![Conditioning Parameters v2 · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_conditioning_scale` | `FLOAT` | 0.5 to 4.0 |
| Required | `refiner_conditioning_scale` | `FLOAT` | 0.5 to 4.0 |
| Required | `target_conditioning_scale` | `FLOAT` | 0.5 to 4.0 |
| Required | `positive_conditioning_scale` | `FLOAT` | 0.25 to 2.0 |
| Required | `negative_conditioning_scale` | `FLOAT` | 0.25 to 2.0 |
| Required | `positive_aesthetic_score` | `FLOAT` | 0.5 to 10.0 |
| Required | `negative_aesthetic_score` | `FLOAT` | 0.5 to 10.0 |
| Required | `precondition_mode` | `COMBO` | Dropdown |
| Required | `precondition_strength` | `FLOAT` | 0.0 to 1.0 |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-12"></a>

### Controlnet Models Selector v2

Workflow ID `SeargeControlnetModels` · Menu `Searge/UI/Inputs`

![Controlnet Models Selector v2 · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_vision` | `COMBO` | Dropdown |
| Required | `canny_checkpoint` | `COMBO` | Dropdown |
| Required | `depth_checkpoint` | `COMBO` | Dropdown |
| Required | `recolor_checkpoint` | `COMBO` | Dropdown |
| Required | `sketch_checkpoint` | `COMBO` | Dropdown |
| Required | `custom_checkpoint` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-13"></a>

### Custom Prompt Mode v2

Workflow ID `SeargeCustomPromptMode` · Menu `Searge/UI/Inputs`

![Custom Prompt Mode v2 · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-14"></a>

### FreeU v2

Workflow ID `SeargeFreeU` · Menu `Searge/UI/Inputs`

![FreeU v2 · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `freeu_mode` | `COMBO` | Dropdown |
| Required | `b1` | `FLOAT` | 1.0 to 1.4 |
| Required | `b2` | `FLOAT` | 1.2 to 1.6 |
| Required | `s1` | `FLOAT` | 0.0 to 1.0 |
| Required | `s2` | `FLOAT` | 0.0 to 1.0 |
| Required | `freeu_version` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-15"></a>

### Generation Parameters v2

Workflow ID `SeargeGenerationParameters` · Menu `Searge/UI/Inputs`

![Generation Parameters v2 · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `image_size_preset` | `COMBO` | Dropdown |
| Required | `image_width` | `INT` | 0 to 16384 |
| Required | `image_height` | `INT` | 0 to 16384 |
| Required | `steps` | `INT` | 1 to 200 |
| Required | `cfg` | `FLOAT` | 0.5 to 30.0 |
| Required | `sampler_preset` | `COMBO` | Dropdown |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `base_vs_refiner_ratio` | `FLOAT` | 0.0 to 1.0 |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-16"></a>

### High Resolution v2

Workflow ID `SeargeHighResolution` · Menu `Searge/UI/Inputs`

![High Resolution v2 · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `hires_mode` | `COMBO` | Dropdown |
| Required | `hires_scale` | `COMBO` | Dropdown |
| Required | `hires_denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `hires_softness` | `FLOAT` | 0.0 to 1.0 |
| Required | `hires_detail_boost` | `FLOAT` | 0.0 to 1.0 |
| Required | `hires_contrast_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `hires_saturation_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `hires_latent_detailer` | `COMBO` | Dropdown |
| Required | `final_upscale_size` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-17"></a>

### Image Saving v2

Workflow ID `SeargeImageSaving` · Menu `Searge/UI/Inputs`

![Image Saving v2 · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `save_parameters_file` | `BOOLEAN` | Boolean |
| Required | `save_folder` | `COMBO` | Dropdown |
| Required | `save_generated_image` | `BOOLEAN` | Boolean |
| Required | `embed_workflow_in_generated` | `BOOLEAN` | Boolean |
| Required | `generated_image_name` | `STRING` | Text |
| Required | `save_high_res_image` | `BOOLEAN` | Boolean |
| Required | `embed_workflow_in_high_res` | `BOOLEAN` | Boolean |
| Required | `high_res_image_name` | `STRING` | Text |
| Required | `save_upscaled_image` | `BOOLEAN` | Boolean |
| Required | `embed_workflow_in_upscaled` | `BOOLEAN` | Boolean |
| Required | `upscaled_image_name` | `STRING` | Text |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-18"></a>

### Image to Image and Inpainting v2

Workflow ID `SeargeImage2ImageAndInpainting` · Menu `Searge/UI/Inputs`

![Image to Image and Inpainting v2 · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Required | `inpaint_mask_blur` | `INT` | 0 to 24 |
| Required | `inpaint_mask_mode` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-19"></a>

### Lora Selector v2

Workflow ID `SeargeLoras` · Menu `Searge/UI/Inputs`

![Lora Selector v2 · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_1` | `COMBO` | Dropdown |
| Required | `lora_1_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_2` | `COMBO` | Dropdown |
| Required | `lora_2_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_3` | `COMBO` | Dropdown |
| Required | `lora_3_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_4` | `COMBO` | Dropdown |
| Required | `lora_4_strength` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_5` | `COMBO` | Dropdown |
| Required | `lora_5_strength` | `FLOAT` | -10.0 to 10.0 |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

<a name="node-20"></a>

### Model Selector v2

Workflow ID `SeargeModelSelector` · Menu `Searge/UI/Inputs`

![Model Selector v2 · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_checkpoint` | `COMBO` | Dropdown |
| Required | `refiner_checkpoint` | `COMBO` | Dropdown |
| Required | `vae_checkpoint` | `COMBO` | Dropdown |
| Optional | `data` | `SRG_DATA_STREAM` | — |
| Output 1 | `data` | `SRG_DATA_STREAM` | — |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
