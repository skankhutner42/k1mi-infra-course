# Phase 7 / Task 4：什么时候引入 TensorRT

## 本节你要学会什么

TensorRT 是后续优化工具，不是迁移第一步。

只有在 ONNX Runtime C++ pipeline 已经正确对齐后，才讨论 TensorRT。

## 你要判断什么

引入 TensorRT 前，至少确认：

```text
ONNX Runtime C++ 输出已对齐
CPU baseline 已记录
性能瓶颈确实在 inference
目标设备有 NVIDIA GPU
模型算子适合 TensorRT
延迟 / 吞吐目标明确
```

## 你要理解什么

TensorRT 主要解决模型推理加速问题。它不能替你修好 preprocess、postprocess 或 shape 错误。

## 你需要回答的问题

```text
为什么不能在 Phase 1 或 Phase 3 就开始 TensorRT？
什么时候 TensorRT 才值得引入？
如果瓶颈在 preprocess，TensorRT 能不能解决？
```

## 通过标准

你能说明 TensorRT 的引入前提和适用场景。
