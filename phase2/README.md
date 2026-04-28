# Phase 2：Python 推理 Pipeline

目标：把推理拆成清晰的阶段：

```text
原始输入 -> preprocess -> model -> postprocess -> 最终结果
```

学习者必须先理解这些边界，再进入 ONNX。

本阶段开始引入一条最小但真实的 preprocess 规则：

```text
raw_input [10.0, 20.0, 30.0]
-> 每个值除以 10.0
-> model input [[1.0, 2.0, 3.0]]
```

后续 C++ 重写 preprocess 时，必须复现这条规则。

本阶段每节课的学习者参考卡在 `phase2/lessons/`。

## 课程

1. `01_pipeline_functions.py`
   - 把一段推理脚本拆成三个函数。

2. `02_tiny_classifier.py`
   - 把输出当作分类 logits，并区分 max logit 和 probability。

3. `03_debug_boundaries.py`
   - 在每个边界打印值和 shape。

4. `04_save_golden.py`
   - 保存 Python golden 输出，后面给 C++ 对齐用。
