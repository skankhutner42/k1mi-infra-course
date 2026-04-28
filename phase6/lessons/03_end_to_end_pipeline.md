# Phase 6 / Task 3：端到端 C++ pipeline

## 本节你要学会什么

把前面的边界连起来：

```text
raw input -> C++ preprocess -> ONNX Runtime C++ -> C++ postprocess
```

## 你要做什么

在 Phase 5 的 ONNX Runtime C++ 已对齐后，把 Phase 6 starter 中的 golden logits 替换为真正的 ONNX Runtime C++ logits。

## 你应该看到什么

端到端报告应至少包含：

```text
preprocess_max_abs_diff:
logits_max_abs_diff:
class_id_match:
score_abs_diff:
final_pass:
```

## 你要理解什么

端到端失败时，不要猜。按边界找第一处不一致：

```text
raw input
preprocess
logits
postprocess
```

## 你需要回答的问题

```text
如果最终结果不一致，你会先检查哪个边界？
为什么？
```

## 通过标准

端到端 C++ pipeline 与 Python golden 对齐。

