# SeargeSDXL · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [Searge/Debug](#group-1) (1)
- [Searge/Magic](#group-2) (3)
- [Searge/Magic/Custom Stages](#group-3) (2)
- [Searge/UI](#group-4) (2)
- [Searge/UI/Inputs](#group-5) (15)
- [Searge/UI/Prompting](#group-6) (4)
- [Searge/_deprecated_/ClipEncoding](#group-7) (3)
- [Searge/_deprecated_/Files](#group-8) (5)
- [Searge/_deprecated_/Floats](#group-9) (3)
- [Searge/_deprecated_/FlowControl](#group-10) (3)
- [Searge/_deprecated_/Inputs](#group-11) (3)
- [Searge/_deprecated_/Integers](#group-12) (4)
- [Searge/_deprecated_/Prompting](#group-13) (2)
- [Searge/_deprecated_/Sampling](#group-14) (5)
- [Searge/_deprecated_/UI](#group-15) (2)
- [Searge/_deprecated_/UI/Generated](#group-16) (1)
- [Searge/_deprecated_/UI/Inputs](#group-17) (7)
- [Searge/_deprecated_/UI/Outputs](#group-18) (7)

</details>

<a name="group-1"></a>

### Searge/Debug

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Debug Printer](ports-01.md#node-1) | `SeargeDebugPrinter` | 1 / 2 | `SRG_DATA_STREAM` |

<a name="group-2"></a>

### Searge/Magic

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Magic Box Pipeline Start](ports-01.md#node-2) | `SeargePipelineStart` | 1 / 2 | `SRG_DATA_STREAM` |
| [Magic Box Pipeline Terminator](ports-01.md#node-3) | `SeargePipelineTerminator` | 0 / 1 | Output node |
| [Searge&#x27;s Magic Box for SDXL](ports-01.md#node-4) | `SeargeMagicBox` | 3 / 2 | `SRG_DATA_STREAM` · `SRG_STAGE_OUTPUT` |

<a name="group-3"></a>

### Searge/Magic/Custom Stages

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [After Upscaling](ports-01.md#node-5) | `SeargeCustomAfterUpscaling` | 1 / 0 | `IMAGE` |
| [After VAE Decode](ports-01.md#node-6) | `SeargeCustomAfterVaeDecode` | 1 / 0 | `IMAGE` |

<a name="group-4"></a>

### Searge/UI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [SeargePreviewImage](ports-01.md#node-7) | `SeargePreviewImage` | 1 / 1 | `IMAGE` |
| [Separator](ports-01.md#node-8) | `SeargeSeparator` | 0 / 0 | No outputs |

<a name="group-5"></a>

### Searge/UI/Inputs

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Advanced Parameters v2](ports-01.md#node-9) | `SeargeAdvancedParameters` | 6 / 1 | `SRG_DATA_STREAM` |
| [Condition Mixing v2](ports-01.md#node-10) | `SeargeConditionMixing` | 0 / 1 | `SRG_DATA_STREAM` |
| [Conditioning Parameters v2](ports-02.md#node-11) | `SeargeConditioningParameters` | 9 / 1 | `SRG_DATA_STREAM` |
| [Controlnet Models Selector v2](ports-02.md#node-12) | `SeargeControlnetModels` | 6 / 1 | `SRG_DATA_STREAM` |
| [Custom Prompt Mode v2](ports-02.md#node-13) | `SeargeCustomPromptMode` | 0 / 1 | `SRG_DATA_STREAM` |
| [FreeU v2](ports-02.md#node-14) | `SeargeFreeU` | 6 / 1 | `SRG_DATA_STREAM` |
| [Generation Parameters v2](ports-02.md#node-15) | `SeargeGenerationParameters` | 10 / 1 | `SRG_DATA_STREAM` |
| [High Resolution v2](ports-02.md#node-16) | `SeargeHighResolution` | 9 / 1 | `SRG_DATA_STREAM` |
| [Image Saving v2](ports-02.md#node-17) | `SeargeImageSaving` | 11 / 1 | `SRG_DATA_STREAM` |
| [Image to Image and Inpainting v2](ports-02.md#node-18) | `SeargeImage2ImageAndInpainting` | 3 / 1 | `SRG_DATA_STREAM` |
| [Lora Selector v2](ports-02.md#node-19) | `SeargeLoras` | 10 / 1 | `SRG_DATA_STREAM` |
| [Model Selector v2](ports-02.md#node-20) | `SeargeModelSelector` | 3 / 1 | `SRG_DATA_STREAM` |
| [Operating Mode v2](ports-03.md#node-21) | `SeargeOperatingMode` | 3 / 1 | `SRG_DATA_STREAM` |
| [Prompt Styles v2](ports-03.md#node-22) | `SeargePromptStyles` | 0 / 1 | `SRG_DATA_STREAM` |
| [Upscale Models Selector v2](ports-03.md#node-23) | `SeargeUpscaleModels` | 4 / 1 | `SRG_DATA_STREAM` |

<a name="group-6"></a>

### Searge/UI/Prompting

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Controlnet Adapter v2](ports-03.md#node-24) | `SeargeControlnetAdapterV2` | 9 / 2 | `SRG_DATA_STREAM` · `IMAGE` |
| [Image Adapter v2](ports-03.md#node-25) | `SeargeImageAdapterV2` | 0 / 4 | `SRG_DATA_STREAM` |
| [Prompt Adapter v2](ports-03.md#node-26) | `SeargePromptAdapterV2` | 0 / 7 | `SRG_DATA_STREAM` |
| [Text Input v2](ports-03.md#node-27) | `SeargeTextInputV2` | 1 / 0 | `SRG_PROMPT_TEXT` |

<a name="group-7"></a>

### Searge/_deprecated_/ClipEncoding

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [SDXL Base Prompt Encoder (Searge)](ports-03.md#node-28) | `SeargeSDXLBasePromptEncoder` | 11 / 0 | `CONDITIONING` |
| [SDXL Prompt Encoder (Searge)](ports-03.md#node-29) | `SeargeSDXLPromptEncoder` | 18 / 0 | `CONDITIONING` |
| [SDXL Refiner Prompt Encoder (Searge)](ports-03.md#node-30) | `SeargeSDXLRefinerPromptEncoder` | 7 / 0 | `CONDITIONING` |

<a name="group-8"></a>

### Searge/_deprecated_/Files

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Checkpoint Loader (Searge)](ports-04.md#node-31) | `SeargeCheckpointLoader` | 1 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Lora Loader (Searge)](ports-04.md#node-32) | `SeargeLoraLoader` | 5 / 0 | `MODEL` · `CLIP` |
| [Save Image (Searge)](ports-04.md#node-33) | `SeargeImageSave` | 4 / 0 | Output node |
| [Upscale Model Loader (Searge)](ports-04.md#node-34) | `SeargeUpscaleModelLoader` | 1 / 0 | `UPSCALE_MODEL` |
| [VAE Loader (Searge)](ports-04.md#node-35) | `SeargeVAELoader` | 1 / 0 | `VAE` |

<a name="group-9"></a>

### Searge/_deprecated_/Floats

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Float Constant](ports-04.md#node-36) | `SeargeFloatConstant` | 1 / 0 | `FLOAT` |
| [Float Math](ports-04.md#node-37) | `SeargeFloatMath` | 4 / 0 | `FLOAT` |
| [Float Pair](ports-04.md#node-38) | `SeargeFloatPair` | 2 / 0 | `FLOAT` |

<a name="group-10"></a>

### Searge/_deprecated_/FlowControl

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [2-Way Muxer for Conditioning](ports-04.md#node-39) | `SeargeConditioningMuxer2` | 3 / 0 | `CONDITIONING` |
| [3-Way Muxer for Latents](ports-04.md#node-40) | `SeargeLatentMuxer3` | 4 / 0 | `LATENT` |
| [5-Way Muxer for Conditioning](ports-05.md#node-41) | `SeargeConditioningMuxer5` | 6 / 0 | `CONDITIONING` |

<a name="group-11"></a>

### Searge/_deprecated_/Inputs

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Enable / Disable](ports-05.md#node-42) | `SeargeEnablerInputs` | 1 / 0 | `ENABLE_STATE` |
| [Sampler Settings](ports-05.md#node-43) | `SeargeSamplerInputs` | 2 / 0 | `SAMPLER_NAME` · `SCHEDULER_NAME` |
| [Save Folder](ports-05.md#node-44) | `SeargeSaveFolderInputs` | 1 / 0 | `SAVE_FOLDER` |

<a name="group-12"></a>

### Searge/_deprecated_/Integers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Integer Constant](ports-05.md#node-45) | `SeargeIntegerConstant` | 1 / 0 | `INT` |
| [Integer Math](ports-05.md#node-46) | `SeargeIntegerMath` | 4 / 0 | `INT` |
| [Integer Pair](ports-05.md#node-47) | `SeargeIntegerPair` | 2 / 0 | `INT` |
| [Integer Scaler](ports-05.md#node-48) | `SeargeIntegerScaler` | 3 / 0 | `INT` |

<a name="group-13"></a>

### Searge/_deprecated_/Prompting

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Prompt combiner](ports-05.md#node-49) | `SeargePromptCombiner` | 3 / 0 | `STRING` |
| [Prompt text input](ports-05.md#node-50) | `SeargePromptText` | 1 / 0 | `STRING` |

<a name="group-14"></a>

### Searge/_deprecated_/Sampling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image2Image Sampler v1 (Searge)](ports-06.md#node-51) | `SeargeSDXLImage2ImageSampler` | 15 / 6 | `IMAGE` |
| [Image2Image Sampler v2 (Searge)](ports-06.md#node-52) | `SeargeSDXLImage2ImageSampler2` | 15 / 6 | `IMAGE` |
| [SDXL Sampler v1 (Searge)](ports-06.md#node-53) | `SeargeSDXLSampler` | 14 / 0 | `LATENT` |
| [SDXL Sampler v2 (Searge)](ports-06.md#node-54) | `SeargeSDXLSampler2` | 14 / 3 | `LATENT` |
| [SDXL Sampler v3 (Searge)](ports-06.md#node-55) | `SeargeSDXLSamplerV3` | 14 / 1 | `LATENT` |

<a name="group-15"></a>

### Searge/_deprecated_/UI

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Parameter Processor](ports-06.md#node-56) | `SeargeParameterProcessor` | 1 / 0 | `PARAMETERS` |
| [Style Preprocessor (wip)](ports-06.md#node-57) | `SeargeStylePreprocessor` | 3 / 0 | `PARAMETER_INPUTS` |

<a name="group-16"></a>

### Searge/_deprecated_/UI/Generated

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Flow Control Parameters](ports-06.md#node-58) | `SeargeGenerated1` | 1 / 0 | `PARAMETERS` · `INT` |

<a name="group-17"></a>

### Searge/_deprecated_/UI/Inputs

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Advanced Parameters](ports-06.md#node-59) | `SeargeInput3` | 7 / 2 | `PARAMETER_INPUTS` |
| [Generation Parameters](ports-06.md#node-60) | `SeargeInput2` | 9 / 1 | `PARAMETER_INPUTS` |
| [HiResFix Parameters](ports-07.md#node-61) | `SeargeInput6` | 7 / 1 | `PARAMETER_INPUTS` |
| [Misc Parameters](ports-07.md#node-62) | `SeargeInput7` | 3 / 1 | `PARAMETER_INPUTS` |
| [Model Names](ports-07.md#node-63) | `SeargeInput4` | 6 / 1 | `MODEL_NAMES` |
| [Prompt Processing](ports-07.md#node-64) | `SeargeInput5` | 5 / 1 | `PARAMETER_INPUTS` |
| [Prompts](ports-07.md#node-65) | `SeargeInput1` | 5 / 3 | `PARAMETER_INPUTS` |

<a name="group-18"></a>

### Searge/_deprecated_/UI/Outputs

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Advanced Parameters](ports-07.md#node-66) | `SeargeOutput3` | 1 / 0 | `PARAMETERS` · `FLOAT` · `INT` … |
| [Generation Parameters](ports-07.md#node-67) | `SeargeOutput2` | 1 / 0 | `PARAMETERS` · `INT` · `FLOAT` … |
| [HiResFix Parameters](ports-07.md#node-68) | `SeargeOutput6` | 1 / 0 | `PARAMETERS` · `INT` · `FLOAT` … |
| [Misc Parameters](ports-07.md#node-69) | `SeargeOutput7` | 1 / 0 | `PARAMETERS` · `FLOAT` |
| [Model Names](ports-07.md#node-70) | `SeargeOutput4` | 1 / 0 | `MODEL_NAMES` · `CHECKPOINT_NAME` · `VAE_NAME` … |
| [Prompt Processing](ports-08.md#node-71) | `SeargeOutput5` | 1 / 0 | `PARAMETERS` · `FLOAT` |
| [Prompts](ports-08.md#node-72) | `SeargeOutput1` | 1 / 0 | `PARAMETERS` · `STRING` · `IMAGE` … |
