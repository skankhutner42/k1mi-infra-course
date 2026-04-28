# Phase 3 / Task 4：比较 PyTorch 和 ONNX Runtime 输出

## 本节你要学会什么

导出成功不等于迁移成功。必须比较同一输入下的数值输出。

## 你要运行什么

通过 Task 3 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/04_compare_pytorch_onnx.py
```

## 你应该看到什么

关键输出：

```text
max_abs_diff:
PASS: PyTorch and ONNX Runtime outputs match.
```

## 你要理解什么

`max_abs_diff` 表示两个输出逐元素相减后，最大的绝对误差。

只要误差小于容差，就认为输出对齐。

## 你需要回答的问题

```text
为什么要比较 max_abs_diff？
PASS 说明了什么？
```

## 通过标准

你能说明 PyTorch 和 ONNX Runtime 在同一输入下输出一致。

