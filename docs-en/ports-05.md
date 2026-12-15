# SeargeSDXL · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `SeargeConditioningMuxer5` · Menu `Searge/_deprecated_/FlowControl`

![5-Way Muxer for Conditioning · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input0` | `CONDITIONING` | Conditioning |
| Required | `input1` | `CONDITIONING` | Conditioning |
| Required | `input2` | `CONDITIONING` | Conditioning |
| Required | `input3` | `CONDITIONING` | Conditioning |
| Required | `input4` | `CONDITIONING` | Conditioning |
| Required | `input_selector` | `INT` | 0 to 4 |
| Output 1 | `output` | `CONDITIONING` | Conditioning |

<a name="node-42"></a>

### Enable / Disable

Workflow ID `SeargeEnablerInputs` · Menu `Searge/_deprecated_/Inputs`

![Enable / Disable · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `state` | `COMBO` | Dropdown |
| Output 1 | `state` | `ENABLE_STATE` | — |

<a name="node-43"></a>

### Sampler Settings

Workflow ID `SeargeSamplerInputs` · Menu `Searge/_deprecated_/Inputs`

![Sampler Settings · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Output 1 | `sampler_name` | `SAMPLER_NAME` | — |
| Output 2 | `scheduler` | `SCHEDULER_NAME` | — |

<a name="node-44"></a>

### Save Folder

Workflow ID `SeargeSaveFolderInputs` · Menu `Searge/_deprecated_/Inputs`

![Save Folder · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `save_to` | `COMBO` | Dropdown |
| Output 1 | `save_to` | `SAVE_FOLDER` | — |

<a name="node-45"></a>

### Integer Constant

Workflow ID `SeargeIntegerConstant` · Menu `Searge/_deprecated_/Integers`

![Integer Constant · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | Integer |
| Output 1 | `value` | `INT` | Integer |

<a name="node-46"></a>

### Integer Math

Workflow ID `SeargeIntegerMath` · Menu `Searge/_deprecated_/Integers`

![Integer Math · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `op` | `COMBO` | Dropdown |
| Required | `a` | `INT` | Integer |
| Required | `b` | `INT` | Integer |
| Required | `c` | `INT` | Integer |
| Output 1 | `result` | `INT` | Integer |

<a name="node-47"></a>

### Integer Pair

Workflow ID `SeargeIntegerPair` · Menu `Searge/_deprecated_/Integers`

![Integer Pair · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value1` | `INT` | Integer |
| Required | `value2` | `INT` | Integer |
| Output 1 | `value 1` | `INT` | Integer |
| Output 2 | `value 2` | `INT` | Integer |

<a name="node-48"></a>

### Integer Scaler

Workflow ID `SeargeIntegerScaler` · Menu `Searge/_deprecated_/Integers`

![Integer Scaler · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | Integer |
| Required | `factor` | `FLOAT` | Float |
| Required | `multiple_of` | `INT` | 0 to 65536 |
| Output 1 | `value` | `INT` | Integer |

<a name="node-49"></a>

### Prompt combiner

Workflow ID `SeargePromptCombiner` · Menu `Searge/_deprecated_/Prompting`

![Prompt combiner · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt1` | `STRING` | Text |
| Required | `separator` | `STRING` | Text |
| Required | `prompt2` | `STRING` | Text |
| Output 1 | `combined prompt` | `STRING` | Text |

<a name="node-50"></a>

### Prompt text input

Workflow ID `SeargePromptText` · Menu `Searge/_deprecated_/Prompting`

![Prompt text input · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Output 1 | `prompt` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
