# 常见问题与 Debug 方法

本文件给用户和 agent 共用。只处理学习过程中常见的定位方式，不替代每节课的验收。

## 先确认你在仓库根目录

大部分命令都要求从仓库根目录运行。

仓库根目录应该能看到：

```text
phase1/
phase2/
docs/
AGENTS.md
```

## Python 命令

本课程默认使用完整 Python 路径：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe'
```

不要默认使用裸 `python`。

## 看 shape 时怎么 debug

优先打印：

```text
value
shape
dtype
```

如果 shape 不符合预期，先问：

```text
batch 维度是多少？
每条样本有多少个数字？
模型期望输入多少个数字？
```

## 做 Python / C++ 对齐时怎么 debug

不要一次看最终结果。按边界分段看：

```text
raw_input
preprocessed
model output / logits
postprocess result
```

每一段都和 golden 文件比较。哪一段第一次不一致，问题通常就在那里。

本课程当前固定契约：

```text
raw_input [10, 20, 30]
preprocess 后是 [1, 2, 3]
model input shape 是 [1, 3]
dtype 是 float32
score 是 max logit，不是 probability
```

## 遇到错误时先贴什么

贴三样东西：

```text
你运行的完整命令
完整错误输出
你当前在哪个目录运行
```
