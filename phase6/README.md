# Phase 6：C++ 重写 Pipeline

目标：用 C++ 重建 Python 推理 pipeline：

```text
raw input -> C++ preprocess -> ONNX Runtime C++ -> C++ postprocess
```

每个边界都必须验证：

1. raw input 与 Python 一致。
2. preprocessed buffer 与 Python golden 文件一致。
3. ONNX Runtime C++ logits 与 Python ONNX Runtime logits 一致。
4. C++ final result 与 Python final result 一致。

本阶段每节课的学习者参考卡在 `phase6/lessons/`。

先保证正确性，不要提前优化。

当前起步文件：

```text
phase6/pipeline.hpp
phase6/pipeline.cpp
phase6/main.cpp
phase6/CMakeLists.txt
```

Phase 2 golden 文件存在后，可以运行：

```powershell
cmake -S phase6 -B build/phase6
cmake --build build/phase6 --config Release
.\build\phase6\Release\phase6_alignment.exe
```

验收门槛：

```text
raw_input_match: PASS
preprocess_max_abs_diff: 0
logits_max_abs_diff: 0
class_id_match: PASS
score_abs_diff: 0
final_pass: PASS
```

Phase 5 完成后，再把 starter 里的 golden logits 替换成 ONNX Runtime C++ logits，并继续使用同一份对齐报告。
