# Phase 5 / Task 3：用 C++ 喂固定输入

## 本节你要学会什么

在 C++ 里构造输入 tensor，调用 ONNX Runtime session。

## 你要运行什么

通过 Task 2 后，从仓库根目录运行：

```powershell
.\build\phase5\Release\ort_fixed_input.exe
```

## 你应该看到什么

关键输出：

```text
output shape: 1 2
output values:
```

## 你要理解什么

C++ 里需要同时准备：

```text
input_data: 连续 float 数据
input_shape: {1, 3}
input name: input
output name: logits
```

这里的 `input_data` 是 preprocess 后的模型输入：

```text
raw_input [10, 20, 30] -> preprocess -> input_data [1, 2, 3]
```

## 你需要回答的问题

```text
C++ 输入 shape 是什么？
输出 shape 是什么？
input name 和 output name 分别是什么？
为什么这里不直接传 raw_input？
```

## 通过标准

程序能加载 ONNX，并打印输出 shape 和输出值。
