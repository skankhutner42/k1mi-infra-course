# Phase 3 / Task 3：用 ONNX Runtime Python 跑推理

## 本节你要学会什么

不用 PyTorch，改用 ONNX Runtime Python 运行同一个 ONNX 模型。

## 你要运行什么

通过 Task 2 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/03_run_ort.py
```

## 你应该看到什么

关键输出：

```text
preprocessed input x:
x shape: (1, 3)
logits shape: (1, 2)
```

## 你要理解什么

这一步证明：

```text
ONNX Runtime 可以加载 ONNX 文件，并对同样 shape 的输入做推理
```

ONNX Runtime 这一层不负责业务预处理。本节传入的是已经 preprocess 后的 tensor：

```text
[[1.0, 2.0, 3.0]]
```

## 你需要回答的问题

```text
ONNX Runtime 的输入 shape 是什么？
输出 logits shape 是什么？
它有没有用 PyTorch model(x)？
它接收的是 raw_input 还是 preprocessed input？
```

## 通过标准

你能说明这一节使用的是 ONNX Runtime，不是 PyTorch 模型执行。
