# 课程路线图

这份路线图给学习者看，用来知道自己正在走哪条路。具体当前进度以 `AGENTS.md` 为准。

## Phase 1：推理直觉

你要建立最小直觉：

```text
输入 tensor -> 模型 -> 输出 tensor
```

学完后，你应该能解释：

- 什么是输入 shape。
- 什么是输出 shape。
- batch 维度是什么意思。
- 模型参数也是数字。

## Phase 2：Python 推理 Pipeline

你要把推理拆成：

```text
raw input -> preprocess -> model -> postprocess -> result
```

学完后，你应该能指出：

- 原始输入在哪里。
- 预处理如何把 raw input 变成模型输入。
- 模型输出是什么。
- 后处理如何变成最终结果。
- `logits` 不是概率，当前 `score` 是最大 logit。

从这一阶段开始，课程会维护一份 inference contract：

```text
input name / shape / dtype
output name / shape
preprocess rule
postprocess rule
```

## Phase 3：ONNX 导出与验证

你要把 PyTorch 模型导出成 ONNX，并用 ONNX Runtime Python 验证输出一致。

重点不是 ONNX 文件本身，而是三个契约：

```text
input name
input shape
input dtype
```

ONNX 模型接收的是 preprocess 后的 tensor，不是业务 raw input。

## Phase 4：C++ 基础（最小集）

你只学推理迁移需要的 C++：

- 编译运行程序。
- 使用 `std::vector<float>` 保存连续数字。
- 把 data 和 shape 分开记录。
- 手写 preprocess。
- 手写 postprocess。
- 读取 Python golden 文件。

## Phase 5：ONNX Runtime C++

你要用 C++ 运行 ONNX 模型。

学完后，你应该知道：

- 如何创建 ONNX Runtime session。
- 如何构造输入 tensor。
- 如何读取输出 tensor。
- 如何比较 C++ 输出和 Python 输出。

## Phase 6：C++ 重写 Pipeline

你要把 Python pipeline 迁移到 C++：

```text
raw input -> C++ preprocess -> ONNX Runtime C++ -> C++ postprocess
```

核心能力是分段对齐，而不是一次写完。

## Phase 7：优化与部署

正确性通过后，才开始优化：

- 计时。
- 复用 buffer。
- 测 batch。
- 打包 CLI。
- 再讨论 TensorRT 是否值得引入。

TensorRT 在本课程里主要是决策题：先判断瓶颈、硬件、算子支持和延迟/吞吐目标，而不是把它当成默认下一步。

## 课程原则

- 先正确，再优化。
- 先 toy model，再真实模型。
- 先 ONNX Runtime CPU/C++ 对齐，再讨论 TensorRT。
- 每一步都要能运行、能解释、能验收。
