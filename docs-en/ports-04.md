# SeargeSDXL · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Checkpoint Loader (Searge)](#node-31) | `SeargeCheckpointLoader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Lora Loader (Searge)](#node-32) | `SeargeLoraLoader` | 5 / 0 | `MODEL` · `CLIP` |
| [Save Image (Searge)](#node-33) | `SeargeImageSave` | 4 / 0 | Output node |
| [Upscale Model Loader (Searge)](#node-34) | `SeargeUpscaleModelLoader` | 1 / 0 | `UPSCALE_MODEL` |
| [VAE Loader (Searge)](#node-35) | `SeargeVAELoader` | 1 / 0 | `VAE` |
| [Float Constant](#node-36) | `SeargeFloatConstant` | 1 / 0 | `FLOAT` |
| [Float Math](#node-37) | `SeargeFloatMath` | 4 / 0 | `FLOAT` |
| [Float Pair](#node-38) | `SeargeFloatPair` | 2 / 0 | `FLOAT` |
| [2-Way Muxer for Conditioning](#node-39) | `SeargeConditioningMuxer2` | 3 / 0 | `CONDITIONING` |
| [3-Way Muxer for Latents](#node-40) | `SeargeLatentMuxer3` | 4 / 0 | `LATENT` |

<a name="node-31"></a>

### Checkpoint Loader (Searge)

Workflow ID `SeargeCheckpointLoader` · Menu `Searge/_deprecated_/Files`

![Checkpoint Loader (Searge) · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `CHECKPOINT_NAME` | — |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |

<a name="node-32"></a>

### Lora Loader (Searge)

Workflow ID `SeargeLoraLoader` · Menu `Searge/_deprecated_/Files`

![Lora Loader (Searge) · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `lora_name` | `LORA_NAME` | — |
| Required | `strength_model` | `FLOAT` | -10.0 to 10.0 |
| Required | `strength_clip` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |

<a name="node-33"></a>

### Save Image (Searge)

Workflow ID `SeargeImageSave` · Menu `Searge/_deprecated_/Files`

![Save Image (Searge) · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `state` | `ENABLE_STATE` | — |
| Required | `save_to` | `SAVE_FOLDER` | — |

This node can serve as a workflow output.

<a name="node-34"></a>

### Upscale Model Loader (Searge)

Workflow ID `SeargeUpscaleModelLoader` · Menu `Searge/_deprecated_/Files`

![Upscale Model Loader (Searge) · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upscaler_name` | `UPSCALER_NAME` | — |
| Output 1 | `UPSCALE_MODEL` | `UPSCALE_MODEL` | — |

<a name="node-35"></a>

### VAE Loader (Searge)

Workflow ID `SeargeVAELoader` · Menu `Searge/_deprecated_/Files`

![VAE Loader (Searge) · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae_name` | `VAE_NAME` | — |
| Output 1 | `VAE` | `VAE` | VAE |

<a name="node-36"></a>

### Float Constant

Workflow ID `SeargeFloatConstant` · Menu `Searge/_deprecated_/Floats`

![Float Constant · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | Float |
| Output 1 | `value` | `FLOAT` | Float |

<a name="node-37"></a>

### Float Math

Workflow ID `SeargeFloatMath` · Menu `Searge/_deprecated_/Floats`

![Float Math · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `op` | `COMBO` | Dropdown |
| Required | `a` | `FLOAT` | Float |
| Required | `b` | `FLOAT` | Float |
| Required | `c` | `FLOAT` | Float |
| Output 1 | `result` | `FLOAT` | Float |

<a name="node-38"></a>

### Float Pair

Workflow ID `SeargeFloatPair` · Menu `Searge/_deprecated_/Floats`

![Float Pair · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value1` | `FLOAT` | Float |
| Required | `value2` | `FLOAT` | Float |
| Output 1 | `value 1` | `FLOAT` | Float |
| Output 2 | `value 2` | `FLOAT` | Float |

<a name="node-39"></a>

### 2-Way Muxer for Conditioning

Workflow ID `SeargeConditioningMuxer2` · Menu `Searge/_deprecated_/FlowControl`

![2-Way Muxer for Conditioning · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input0` | `CONDITIONING` | Conditioning |
| Required | `input1` | `CONDITIONING` | Conditioning |
| Required | `input_selector` | `INT` | 0 to 1 |
| Output 1 | `output` | `CONDITIONING` | Conditioning |

<a name="node-40"></a>

### 3-Way Muxer for Latents

Workflow ID `SeargeLatentMuxer3` · Menu `Searge/_deprecated_/FlowControl`

![3-Way Muxer for Latents · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input0` | `LATENT` | Latent samples |
| Required | `input1` | `LATENT` | Latent samples |
| Required | `input2` | `LATENT` | Latent samples |
| Required | `input_selector` | `INT` | 0 to 2 |
| Output 1 | `output` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
