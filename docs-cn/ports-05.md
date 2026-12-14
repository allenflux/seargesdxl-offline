# SeargeSDXL · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [5-Way Muxer for Conditioning](#node-41) | `SeargeConditioningMuxer5` | 6 / 0 | `CONDITIONING` |
| [Enable / Disable](#node-42) | `SeargeEnablerInputs` | 1 / 0 | `ENABLE_STATE` |
| [Sampler Settings](#node-43) | `SeargeSamplerInputs` | 2 / 0 | `SAMPLER_NAME` · `SCHEDULER_NAME` |
| [Save Folder](#node-44) | `SeargeSaveFolderInputs` | 1 / 0 | `SAVE_FOLDER` |
| [Integer Constant](#node-45) | `SeargeIntegerConstant` | 1 / 0 | `INT` |
| [Integer Math](#node-46) | `SeargeIntegerMath` | 4 / 0 | `INT` |
| [Integer Pair](#node-47) | `SeargeIntegerPair` | 2 / 0 | `INT` |
| [Integer Scaler](#node-48) | `SeargeIntegerScaler` | 3 / 0 | `INT` |
| [Prompt combiner](#node-49) | `SeargePromptCombiner` | 3 / 0 | `STRING` |
| [Prompt text input](#node-50) | `SeargePromptText` | 1 / 0 | `STRING` |

<a name="node-41"></a>

### 5-Way Muxer for Conditioning

工作流标识 `SeargeConditioningMuxer5`　·　菜单 `Searge/_deprecated_/FlowControl`

![5-Way Muxer for Conditioning · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input0` | `CONDITIONING` | 条件数据 |
| 必填 | `input1` | `CONDITIONING` | 条件数据 |
| 必填 | `input2` | `CONDITIONING` | 条件数据 |
| 必填 | `input3` | `CONDITIONING` | 条件数据 |
| 必填 | `input4` | `CONDITIONING` | 条件数据 |
| 必填 | `input_selector` | `INT` | 0 ～ 4 |
| 输出 1 | `output` | `CONDITIONING` | 条件数据 |

<a name="node-42"></a>

### Enable / Disable

工作流标识 `SeargeEnablerInputs`　·　菜单 `Searge/_deprecated_/Inputs`

![Enable / Disable · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `state` | `COMBO` | 下拉选项 |
| 输出 1 | `state` | `ENABLE_STATE` | — |

<a name="node-43"></a>

### Sampler Settings

工作流标识 `SeargeSamplerInputs`　·　菜单 `Searge/_deprecated_/Inputs`

![Sampler Settings · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `sampler_name` | `SAMPLER_NAME` | — |
| 输出 2 | `scheduler` | `SCHEDULER_NAME` | — |

<a name="node-44"></a>

### Save Folder

工作流标识 `SeargeSaveFolderInputs`　·　菜单 `Searge/_deprecated_/Inputs`

![Save Folder · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `save_to` | `COMBO` | 下拉选项 |
| 输出 1 | `save_to` | `SAVE_FOLDER` | — |

<a name="node-45"></a>

### Integer Constant

工作流标识 `SeargeIntegerConstant`　·　菜单 `Searge/_deprecated_/Integers`

![Integer Constant · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 整数 |
| 输出 1 | `value` | `INT` | 整数 |

<a name="node-46"></a>

### Integer Math

工作流标识 `SeargeIntegerMath`　·　菜单 `Searge/_deprecated_/Integers`

![Integer Math · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `op` | `COMBO` | 下拉选项 |
| 必填 | `a` | `INT` | 整数 |
| 必填 | `b` | `INT` | 整数 |
| 必填 | `c` | `INT` | 整数 |
| 输出 1 | `result` | `INT` | 整数 |

<a name="node-47"></a>

### Integer Pair

工作流标识 `SeargeIntegerPair`　·　菜单 `Searge/_deprecated_/Integers`

![Integer Pair · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value1` | `INT` | 整数 |
| 必填 | `value2` | `INT` | 整数 |
| 输出 1 | `value 1` | `INT` | 整数 |
| 输出 2 | `value 2` | `INT` | 整数 |

<a name="node-48"></a>

### Integer Scaler

工作流标识 `SeargeIntegerScaler`　·　菜单 `Searge/_deprecated_/Integers`

![Integer Scaler · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 整数 |
| 必填 | `factor` | `FLOAT` | 浮点数 |
| 必填 | `multiple_of` | `INT` | 0 ～ 65536 |
| 输出 1 | `value` | `INT` | 整数 |

<a name="node-49"></a>

### Prompt combiner

工作流标识 `SeargePromptCombiner`　·　菜单 `Searge/_deprecated_/Prompting`

![Prompt combiner · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt1` | `STRING` | 文本 |
| 必填 | `separator` | `STRING` | 文本 |
| 必填 | `prompt2` | `STRING` | 文本 |
| 输出 1 | `combined prompt` | `STRING` | 文本 |

<a name="node-50"></a>

### Prompt text input

工作流标识 `SeargePromptText`　·　菜单 `Searge/_deprecated_/Prompting`

![Prompt text input · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 输出 1 | `prompt` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
