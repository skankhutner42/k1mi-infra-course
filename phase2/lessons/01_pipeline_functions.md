# Phase 2 / Task 1：拆出推理 pipeline

## 本节你要学会什么

完整推理不是只有 `model(x)`，而是：

```text
raw input -> preprocess -> model -> postprocess -> result
```

## 你要运行什么

从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/01_pipeline_functions.py
```

## 你应该看到什么

重点看这些输出：

```text
raw_input: [10.0, 20.0, 30.0]
preprocess rule: each value / 10.0
preprocessed x:
x shape:
raw model output y:
y shape:
postprocess result:
```

## 你要理解什么

三个函数的职责：

```text
preprocess(raw_input): 原始输入 -> 归一化后的 tensor
run_model(model, x): tensor -> 模型原始输出
postprocess(y): 模型原始输出 -> Python 结果
```

本课程从这里开始区分两种输入：

```text
raw_input: 业务原始值，例如 [10.0, 20.0, 30.0]
model input: 模型真正接收的 tensor，例如 [[1.0, 2.0, 3.0]]
```

## 你需要回答的问题

```text
preprocess 做了什么？
run_model 做了什么？
postprocess 做了什么？
```

## 通过标准

你能在代码里指出三个函数，并用自己的话说出每个函数的输入和输出。
