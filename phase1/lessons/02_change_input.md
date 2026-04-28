# Phase 1 / Task 2：修改输入并观察输出

## 本节你要学会什么

同一个模型，输入不同，输出通常也会不同。

本节仍然只做推理，不做训练。

## 你要运行什么

通过 Task 1 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase1/02_change_input.py
```

## 你需要读哪些代码

运行后，打开：

```text
phase1/02_change_input.py
```

本节只读下面两类代码：

```python
x = torch.tensor(...)
```

这类代码创建输入值。

```python
y = model(x)
```

这类代码把输入 `x` 送进模型，得到输出 `y`。

本节暂时不用读懂：

- `class TinyModel(...)`
- `nn.Linear(...)`
- `model.eval()`
- `torch.no_grad()`

这些后面会逐步讲，现在只需要知道：输入 `x` 变了，输出 `y` 通常也会变。

## 你应该观察什么

重点看两件事：

```text
input x
output y
```

然后回到代码里找：

```text
x = torch.tensor(...)
y = model(x)
```

前者控制输入值，后者执行推理。

## 你需要回答的问题

```text
哪一行代码控制了输入值？
输入值改变后，输出 y 有没有改变？
```

## 通过标准

你能说明：

- 输入值来自 `torch.tensor(...)`。
- 本节没有训练模型。
- 只是同一个模型接收不同输入，所以输出会变化。
