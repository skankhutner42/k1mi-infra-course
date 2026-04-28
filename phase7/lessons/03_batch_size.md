# Phase 7 / Task 3：测试 batch size

## 本节你要学会什么

batch size 会影响：

```text
单条延迟
整体吞吐
内存占用
```

## 你要做什么

用不同 batch size 跑同一个 pipeline，记录：

```text
batch_size
total_ms
avg_ms_per_sample
```

## 你应该观察什么

batch 变大时：

```text
总耗时通常会上升
平均每条样本耗时可能下降
内存占用可能上升
```

## 你要理解什么

低延迟和高吞吐不是同一个目标。

还要检查模型是否支持你想喂的 batch。当前早期 ONNX 导出使用固定 shape：

```text
[1, 3]
```

如果要让同一个 ONNX 模型接受 batch=2，导出时需要明确设计动态 batch，或重新导出对应 shape 的模型。

## 你需要回答的问题

```text
batch size 变大后，total_ms 和 avg_ms_per_sample 分别怎么变？
什么时候应该用 batch=1？
当前 ONNX 输入 shape 是否允许直接喂 batch=2？
```

## 通过标准

你能解释延迟和吞吐的取舍，并知道 batch 行为受 ONNX 输入 shape 约束。
