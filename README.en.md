# SeargeSDXL

[简体中文](README.md) · English

## About

Organize SDXL model settings, prompt mixing, and ControlNet guidance into a reusable workflow. Add custom processing after decoding or upscaling.

**Features**

- Adjustable sampling split between the base model and refiner
- Independent scaling, denoising and detail controls for the high-resolution pass
- Custom processing hooks after decoding or upscaling

<details>
<summary>Supported options for common parameters</summary>

- [Generation Parameters v2](docs-en/ports-02.md#node-15) · `scheduler`  
  `simple` · `sgm_uniform` · `karras` · `exponential` · `ddim_uniform` · `beta` · `normal` · `linear_quadratic` · `kl_optimal`
- [High Resolution v2](docs-en/ports-02.md#node-16) · `hires_mode`  
  `none` · `simple - fast` · `normal`

</details>

<a name="catalog"></a>

[Browse all 72 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Mix prompt conditioning and upscale the result</summary>

1. Load the base model.
2. Write and mix prompt conditions.
3. Set the sampling parameters.
4. Decode and upscale the image.

Nodes · [Checkpoint Loader (Searge)](docs-en/ports-04.md#node-31) · [Condition Mixing v2](docs-en/ports-01.md#node-10) · [Generation Parameters v2](docs-en/ports-02.md#node-15) · [High Resolution v2](docs-en/ports-02.md#node-16)

![Mix prompt conditioning and upscale the result (Chinese diagram)](docs-cn/art/workflow.svg)

![Checkpoint Loader (Searge) wiring diagram](docs-cn/art/node-031.svg)

</details>

<details>
<summary>Multiply and add integers</summary>

The expression `a * b + c` uses `7`, `6` and `5` in that order.

Example node · [Integer Math](docs-en/ports-05.md#node-46)

![Multiply and add integers](docs-cn/art/node-046.svg)

</details>

## ComfyUI workflow

[Multiply and add integers · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/129-integer-math.json)

The preview should contain `47`.

[Layer prompts in SDXL Reborn 4.3 · JSON](workflow/Searge-SDXL-Reborn-v4_3.json)

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install seargesdxl-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Condition Mixing v2`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
