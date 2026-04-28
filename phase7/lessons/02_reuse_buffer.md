# Phase 7 / Task 2：复用 buffer

## 本节你要学会什么

推理热路径里频繁分配内存会影响延迟稳定性。

优化方向：

```text
提前分配
重复使用
避免每次请求 new vector
```

## 你要做什么

在已有 pipeline 中找出每次请求都会重新创建的 buffer，例如：

```text
input buffer
preprocessed buffer
logits buffer
shape vector
```

注意：shape 通常可以作为固定配置复用；data buffer 才是每次请求会写入的新内容。

## 你应该观察什么

修改前后比较：

```text
total_ms
每阶段 ms
输出是否仍然对齐
```

## 你要理解什么

优化不能破坏正确性。每次优化后都要重新跑对齐报告。

## 你需要回答的问题

```text
哪些 buffer 可以复用？
优化后输出有没有变化？
```

## 通过标准

热路径减少不必要分配，并且对齐报告仍然 PASS。
