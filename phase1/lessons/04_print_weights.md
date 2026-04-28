# Phase 1 / Task 4：查看模型参数

## 本节你要学会什么

模型不是魔法。这个 tiny model 里真正保存的是两组数字：

```text
weight
bias
```

## 你要运行什么

通过 Task 3 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/04_print_weights.py
```

## 你应该看到什么

关键输出：

```text
linear.weight shape: (2, 3)
linear.bias shape: (2,)
```

## 你要理解什么

`Linear(in_features=3, out_features=2)` 的参数形状是：

```text
weight: (2, 3)
bias:   (2,)
```

意思是：模型把每条 3 个数字的输入，变成每条 2 个数字的输出。

## 你需要回答的问题

```text
weight shape: (2, 3) 里的 2 和 3 分别来自哪里？
bias shape: (2,) 为什么只有 2 个数字？
```

## 通过标准

你能说明：

- `3` 对应输入特征数。
- `2` 对应输出数字数。
- bias 每个输出数字有一个偏置。

