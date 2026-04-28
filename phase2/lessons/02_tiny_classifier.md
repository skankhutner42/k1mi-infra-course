# Phase 2 / Task 2：把输出当成分类结果

## 本节你要学会什么

模型输出两个数字。我们先把它们当成两个类别的分数：

```text
index 0 -> negative
index 1 -> positive
```

最大值所在的下标就是 `class_id`。

## 你要运行什么

通过 Task 1 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/02_tiny_classifier.py
```

## 你应该看到什么

关键输出：

```text
logits:
result:
```

`result` 里会有：

```text
class_id
class_name
score
```

## 你要理解什么

`logits` 是模型的原始输出。最大 logit 的下标决定 `class_id`：

```text
argmax(logits) -> 最大值的下标 -> class_id
```

注意：本节里的 `score` 是最大 logit，不是概率。脚本会额外打印
`probability_for_class`，只是为了提醒你这两个概念不同：

```text
max logit: 原始分数
probability: softmax 后的概率感数值
```

## 你需要回答的问题

```text
class_id 是怎么从 logits 得到的？
score 是哪个数字？它是不是概率？
```

## 通过标准

你能说明：

- `class_id` 来自最大 logit 的下标。
- `score` 是最大 logit 的值。
- `score` 不是概率。
