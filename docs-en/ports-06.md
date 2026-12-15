# SeargeSDXL · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `SeargeSDXLImage2ImageSampler` · Menu `Searge/_deprecated_/Sampling`

![Image2Image Sampler v1 (Searge) · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_model` | `MODEL` | Diffusion model |
| Required | `base_positive` | `CONDITIONING` | Conditioning |
| Required | `base_negative` | `CONDITIONING` | Conditioning |
| Required | `refiner_model` | `MODEL` | Diffusion model |
| Required | `refiner_positive` | `CONDITIONING` | Conditioning |
| Required | `refiner_negative` | `CONDITIONING` | Conditioning |
| Required | `image` | `IMAGE` | Image batch |
| Required | `vae` | `VAE` | VAE |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 0 to 200 |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `sampler_name` | `SAMPLER_NAME` | — |
| Required | `scheduler` | `SCHEDULER_NAME` | — |
| Required | `base_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `upscale_model` | `UPSCALE_MODEL` | — |
| Optional | `scaled_width` | `INT` | 0 to 16384 |
| Optional | `scaled_height` | `INT` | 0 to 16384 |
| Optional | `noise_offset` | `INT` | 0 to 1 |
| Optional | `refiner_strength` | `FLOAT` | 0.1 to 1.0 |
| Optional | `softness` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-52"></a>

### Image2Image Sampler v2 (Searge)

Workflow ID `SeargeSDXLImage2ImageSampler2` · Menu `Searge/_deprecated_/Sampling`

![Image2Image Sampler v2 (Searge) · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_model` | `MODEL` | Diffusion model |
| Required | `base_positive` | `CONDITIONING` | Conditioning |
| Required | `base_negative` | `CONDITIONING` | Conditioning |
| Required | `refiner_model` | `MODEL` | Diffusion model |
| Required | `refiner_positive` | `CONDITIONING` | Conditioning |
| Required | `refiner_negative` | `CONDITIONING` | Conditioning |
| Required | `image` | `IMAGE` | Image batch |
| Required | `vae` | `VAE` | VAE |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 0 to 200 |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `sampler_name` | `SAMPLER_NAME` | — |
| Required | `scheduler` | `SCHEDULER_NAME` | — |
| Required | `base_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `upscale_model` | `UPSCALE_MODEL` | — |
| Optional | `scaled_width` | `INT` | 0 to 16384 |
| Optional | `scaled_height` | `INT` | 0 to 16384 |
| Optional | `noise_offset` | `INT` | 0 to 1 |
| Optional | `refiner_strength` | `FLOAT` | 0.1 to 1.0 |
| Optional | `softness` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-53"></a>

### SDXL Sampler v1 (Searge)

Workflow ID `SeargeSDXLSampler` · Menu `Searge/_deprecated_/Sampling`

![SDXL Sampler v1 (Searge) · wiring diagram](../docs-cn/art/node-053.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_model` | `MODEL` | Diffusion model |
| Required | `base_positive` | `CONDITIONING` | Conditioning |
| Required | `base_negative` | `CONDITIONING` | Conditioning |
| Required | `refiner_model` | `MODEL` | Diffusion model |
| Required | `refiner_positive` | `CONDITIONING` | Conditioning |
| Required | `refiner_negative` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 1000 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `base_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-54"></a>

### SDXL Sampler v2 (Searge)

Workflow ID `SeargeSDXLSampler2` · Menu `Searge/_deprecated_/Sampling`

![SDXL Sampler v2 (Searge) · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_model` | `MODEL` | Diffusion model |
| Required | `base_positive` | `CONDITIONING` | Conditioning |
| Required | `base_negative` | `CONDITIONING` | Conditioning |
| Required | `refiner_model` | `MODEL` | Diffusion model |
| Required | `refiner_positive` | `CONDITIONING` | Conditioning |
| Required | `refiner_negative` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 200 |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `sampler_name` | `SAMPLER_NAME` | — |
| Required | `scheduler` | `SCHEDULER_NAME` | — |
| Required | `base_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `refiner_prep_steps` | `INT` | 0 to 10 |
| Optional | `noise_offset` | `INT` | 0 to 1 |
| Optional | `refiner_strength` | `FLOAT` | 0.01 to 1.0 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-55"></a>

### SDXL Sampler v3 (Searge)

Workflow ID `SeargeSDXLSamplerV3` · Menu `Searge/_deprecated_/Sampling`

![SDXL Sampler v3 (Searge) · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_model` | `MODEL` | Diffusion model |
| Required | `base_positive` | `CONDITIONING` | Conditioning |
| Required | `base_negative` | `CONDITIONING` | Conditioning |
| Required | `refiner_model` | `MODEL` | Diffusion model |
| Required | `refiner_positive` | `CONDITIONING` | Conditioning |
| Required | `refiner_negative` | `CONDITIONING` | Conditioning |
| Required | `latent_image` | `LATENT` | Latent samples |
| Required | `noise_seed` | `INT` | Integer |
| Required | `steps` | `INT` | 1 to 200 |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `sampler_name` | `SAMPLER_NAME` | — |
| Required | `scheduler` | `SCHEDULER_NAME` | — |
| Required | `base_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Optional | `refiner_prep_steps` | `INT` | 0 to 10 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-56"></a>

### Parameter Processor

Workflow ID `SeargeParameterProcessor` · Menu `Searge/_deprecated_/UI`

![Parameter Processor · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputs` | `PARAMETER_INPUTS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |

<a name="node-57"></a>

### Style Preprocessor (wip)

Workflow ID `SeargeStylePreprocessor` · Menu `Searge/_deprecated_/UI`

![Style Preprocessor (wip) · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputs` | `PARAMETER_INPUTS` | — |
| Required | `active_style_name` | `STRING` | Text |
| Required | `style_definitions` | `STRING` | Text |
| Output 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-58"></a>

### Flow Control Parameters

Workflow ID `SeargeGenerated1` · Menu `Searge/_deprecated_/UI/Generated`

![Flow Control Parameters · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `parameters` | `PARAMETERS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |
| Output 2 | `operation_selector` | `INT` | Integer |
| Output 3 | `prompt_style_selector` | `INT` | Integer |
| Output 4 | `prompt_style_group` | `INT` | Integer |

<a name="node-59"></a>

### Advanced Parameters

Workflow ID `SeargeInput3` · Menu `Searge/_deprecated_/UI/Inputs`

![Advanced Parameters · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `base_ratio` | `FLOAT` | 0.0 to 1.0 |
| Required | `refiner_strength` | `FLOAT` | 0.1 to 1.0 |
| Required | `refiner_intensity` | `COMBO` | Dropdown |
| Required | `precondition_steps` | `INT` | 0 to 10 |
| Required | `batch_size` | `INT` | 1 to 4 |
| Required | `upscale_resolution_factor` | `FLOAT` | 0.25 to 4.0 |
| Required | `save_upscaled_image` | `COMBO` | Dropdown |
| Optional | `inputs` | `PARAMETER_INPUTS` | — |
| Optional | `denoise` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `inputs` | `PARAMETER_INPUTS` | — |

<a name="node-60"></a>

### Generation Parameters

Workflow ID `SeargeInput2` · Menu `Searge/_deprecated_/UI/Inputs`

![Generation Parameters · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Required | `image_width` | `INT` | 0 to 16384 |
| Required | `image_height` | `INT` | 0 to 16384 |
| Required | `steps` | `INT` | 0 to 200 |
| Required | `cfg` | `FLOAT` | 0.0 to 30.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Required | `save_image` | `COMBO` | Dropdown |
| Required | `save_directory` | `COMBO` | Dropdown |
| Optional | `inputs` | `PARAMETER_INPUTS` | — |
| Output 1 | `inputs` | `PARAMETER_INPUTS` | — |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
