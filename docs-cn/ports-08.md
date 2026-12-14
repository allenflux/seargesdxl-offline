# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Prompt Processing](#node-71) | `SeargeOutput5` | 1 / 0 | `PARAMETERS` · `FLOAT` |
| [Prompts](#node-72) | `SeargeOutput1` | 1 / 0 | `PARAMETERS` · `STRING` · `IMAGE` … |

<a name="node-71"></a>

### Prompt Processing

工作流标识 `SeargeOutput5`　·　菜单 `Searge/_deprecated_/UI/Outputs`

```mermaid
flowchart LR
    N["Prompt Processing"]
    A["parameters · PARAMETERS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS<br/>base_conditioning_scale · FLOAT<br/>refiner_conditioning_scale · FLOAT<br/>style_prompt_power · FLOAT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `parameters` | `PARAMETERS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |
| 输出 2 | `base_conditioning_scale` | `FLOAT` | 浮点数 |
| 输出 3 | `refiner_conditioning_scale` | `FLOAT` | 浮点数 |
| 输出 4 | `style_prompt_power` | `FLOAT` | 浮点数 |
| 输出 5 | `negative_style_power` | `FLOAT` | 浮点数 |

<a name="node-72"></a>

### Prompts

工作流标识 `SeargeOutput1`　·　菜单 `Searge/_deprecated_/UI/Outputs`

```mermaid
flowchart LR
    N["Prompts"]
    A["parameters · PARAMETERS"] -->|必填| N
    N -->|输出| Z["parameters · PARAMETERS<br/>main_prompt · STRING<br/>secondary_prompt · STRING<br/>style_prompt · STRING<br/>另有 4 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `parameters` | `PARAMETERS` | — |
| 输出 1 | `parameters` | `PARAMETERS` | — |
| 输出 2 | `main_prompt` | `STRING` | 文本 |
| 输出 3 | `secondary_prompt` | `STRING` | 文本 |
| 输出 4 | `style_prompt` | `STRING` | 文本 |
| 输出 5 | `negative_prompt` | `STRING` | 文本 |
| 输出 6 | `negative_style` | `STRING` | 文本 |
| 输出 7 | `image` | `IMAGE` | 图像批次 |
| 输出 8 | `mask` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)
