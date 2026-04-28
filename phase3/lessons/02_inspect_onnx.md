# Phase 3 / Task 2：查看 ONNX 输入输出

## 本节你要学会什么

导出 ONNX 后，要先检查模型的输入输出信息。

## 你要运行什么

通过 Task 1 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/02_inspect_onnx.py
```

## 你应该看到什么

关键输出：

```text
inputs:
input [1, 3]

outputs:
logits [1, 2]
```

## 你要理解什么

ONNX Runtime 后面要按这些名字喂数据：

```text
input name: input
output name: logits
```

这里的 `[1, 3]` 是固定 batch=1 的模型输入 shape。后面讨论 batch 时，会再区分固定 batch 和动态 batch。

## 你需要回答的问题

```text
ONNX 模型的输入名是什么？
输入 shape 是什么？
输出名是什么？
输出 shape 是什么？
```

## 通过标准

你能读出 ONNX 的输入输出名字和 shape。
