# Phase 1 / Task 1：第一次模型推理

## 本节你要学会什么

你只需要建立一个最小直觉：

```text
输入 tensor -> 模型 -> 输出 tensor
```

本节不讨论训练、不讨论 ONNX、不讨论 C++。

## 你要运行什么

从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/01_first_inference.py
```

## 你需要读哪些代码

运行后，打开：

```text
phase1/01_first_inference.py
```

本节只读下面三类代码：

```python
x = torch.tensor([[1.0, 2.0, 3.0]])
```

这行创建输入 `x`。外层 `[]` 表示 1 条样本，内层 3 个数字表示每条样本有 3 个输入数字。

```python
y = model(x)
```

这行执行一次模型推理：把输入 `x` 送进模型，得到输出 `y`。

```python
print("x shape:", tuple(x.shape))
print("y shape:", tuple(y.shape))
```

这两行打印输入和输出的形状。

本节暂时不用读懂：

- `class TinyModel(...)`
- `torch.nn.Linear(...)`
- `torch.manual_seed(0)`
- `model.eval()`
- `torch.no_grad()`

这些后面会逐步讲。现在只需要看清楚：输入 `x` 有 shape，输出 `y` 也有 shape。

## 你应该看到什么

关键输出是：

```text
x shape: (1, 3)
y shape: (1, 2)
```

中间的具体数字可以先不管。

## 你要理解什么

`x shape: (1, 3)` 的意思是：

```text
1 条输入样本
每条样本有 3 个数字
```

`y shape: (1, 2)` 的意思是：

```text
1 条输出结果
每条结果有 2 个数字
```

可以先把它记成：

```text
(batch, features)
```

在这个例子里：

```text
x: (1, 3) -> 1 条样本，每条 3 个输入数字
y: (1, 2) -> 1 条样本，每条 2 个输出数字
```

## 你需要回答的问题

运行后，把输出贴给 agent，并回答：

```text
x shape: (1, 3) 里的 1 和 3 分别是什么意思？
y shape: (1, 2) 里的 1 和 2 分别是什么意思？
```

## 通过标准

你能用自己的话说出：

- 第一个维度是 batch size。
- 第二个维度是每条样本的输入特征数或输出数字数。

## 常见错误

错误理解：

```text
1 是第一个输入值。
3 是 batch size。
2 表示两条样本。
```

正确理解：

```text
第一个维度表示几条样本。
第二个维度表示每条样本有几个数字。
```
