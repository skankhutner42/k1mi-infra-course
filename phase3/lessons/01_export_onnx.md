# Phase 3 / Task 1：导出 ONNX

## 本节你要学会什么

把 PyTorch 模型导出成一个 ONNX 文件。

本节重点不是研究 ONNX 内部结构，而是知道导出时要固定：

```text
输入名
输入 shape
输入 dtype
输出名
输出 shape
```

## 你要运行什么

通过 Phase 2 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/01_export_onnx.py
```

## 你应该看到什么

关键输出：

```text
exported:
```

生成文件：

```text
artifacts/tiny_classifier.onnx
```

## 你要理解什么

`example_input` 告诉 exporter：

```text
模型输入 dtype 是 float32
模型输入 shape 是 (1, 3)
```

注意：这里的输入是模型输入 tensor，也就是 Phase 2 preprocess 之后的值。

```text
raw_input [10, 20, 30] -> preprocess -> example_input [[1, 2, 3]]
```

## 你需要回答的问题

```text
这个 ONNX 模型的输入名是什么？
输出名是什么？
example_input 的 shape 是什么？
它是 raw_input 还是 preprocess 后的模型输入？
```

## 通过标准

你能说明导出时固定了 input name、input shape、input dtype 和 output name。
