# SeargeSDXL · Node reference

[Node index](nodes.md) · [Previous](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Prompt Processing](#node-71) | `SeargeOutput5` | 1 / 0 | `PARAMETERS` · `FLOAT` |
| [Prompts](#node-72) | `SeargeOutput1` | 1 / 0 | `PARAMETERS` · `STRING` · `IMAGE` … |

<a name="node-71"></a>

### Prompt Processing

Workflow ID `SeargeOutput5` · Menu `Searge/_deprecated_/UI/Outputs`

![Prompt Processing · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `parameters` | `PARAMETERS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |
| Output 2 | `base_conditioning_scale` | `FLOAT` | Float |
| Output 3 | `refiner_conditioning_scale` | `FLOAT` | Float |
| Output 4 | `style_prompt_power` | `FLOAT` | Float |
| Output 5 | `negative_style_power` | `FLOAT` | Float |

<a name="node-72"></a>

### Prompts

Workflow ID `SeargeOutput1` · Menu `Searge/_deprecated_/UI/Outputs`

![Prompts · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `parameters` | `PARAMETERS` | — |
| Output 1 | `parameters` | `PARAMETERS` | — |
| Output 2 | `main_prompt` | `STRING` | Text |
| Output 3 | `secondary_prompt` | `STRING` | Text |
| Output 4 | `style_prompt` | `STRING` | Text |
| Output 5 | `negative_prompt` | `STRING` | Text |
| Output 6 | `negative_style` | `STRING` | Text |
| Output 7 | `image` | `IMAGE` | Image batch |
| Output 8 | `mask` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-07.md)
