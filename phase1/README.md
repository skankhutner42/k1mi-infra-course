# Phase 1：推理直觉

目标：建立一个最小直觉：

```text
输入 tensor -> 模型 -> 输出 tensor
```

本阶段只使用很小、确定性的例子。不要讨论 ONNX、C++、TensorRT、CUDA 或真实模型部署。

本阶段每节课的学习者参考卡在 `phase1/lessons/`。

## 课程

1. `01_first_inference.py`
   - 跑一次最小 PyTorch 模型。
   - 验收：学习者能解释 `x shape: (1, 3)` 和 `y shape: (1, 2)`。

2. `02_change_input.py`
   - 修改输入值，观察输出变化。
   - 验收：学习者能指出哪一行控制输入。

3. `03_batch_size.py`
   - 修改 batch size。
   - 验收：学习者能解释为什么输出的 batch 维度也会变化。

4. `04_print_weights.py`
   - 打印 weights 和 bias。
   - 验收：学习者理解模型参数也是普通数字。
