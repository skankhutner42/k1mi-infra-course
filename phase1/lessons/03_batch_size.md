# Phase 1 / Task 3：理解 batch size

## 本节你要学会什么

你要看懂：

```text
(1, 3) -> (1, 2)
(2, 3) -> (2, 2)
```

第一个维度变大，表示一次输入了更多条样本。

## 你要运行什么

通过 Task 2 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/03_batch_size.py
```

## 你应该看到什么

关键输出：

```text
x shape: (2, 3)
y shape: (2, 2)
```

## 你要理解什么

`x shape: (2, 3)`：

```text
2 条输入样本
每条样本 3 个数字
```

`y shape: (2, 2)`：

```text
2 条输出结果
每条结果 2 个数字
```

## 你需要回答的问题

```text
为什么 x 的 batch 是 2？
为什么 y 的 batch 也变成 2？
```

## 通过标准

你能说明：

- 输入有两行，所以 batch size = 2。
- 模型会对 batch 里的每条样本各输出一份结果。

## 常见错误

错误理解：

```text
batch size = 每条样本有几个数字
```

正确理解：

```text
batch size = 一次送进模型的样本条数
```

