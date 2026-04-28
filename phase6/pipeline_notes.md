# Phase 6 Pipeline 备注

对齐顺序：

1. 比较输入值。
2. 比较预处理后的 tensor 值。
3. 比较模型输出值。
4. 比较 postprocess 后的 class id 和 score。

当前课程固定推理契约：

```text
raw_input [10, 20, 30]
preprocess: 每个值除以 10
model input [1, 2, 3], shape [1, 3], dtype float32
output logits shape [1, 2]
score 是 max logit，不是 probability
```

常见不一致原因：

- dtype 不同：Python `float64` vs C++ `float`。
- shape 不同：`(3,)` vs `(1, 3)`。
- 内存顺序错了。
- 漏了 normalization。
- argmax 遇到相同最大值时行为不同。
- 比较的是四舍五入后的打印值，而不是原始 float 值。
