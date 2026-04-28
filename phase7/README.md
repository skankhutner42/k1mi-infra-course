# Phase 7：优化与部署

目标：让已经正确的 C++ pipeline 更快、更适合部署。

本阶段每节课的学习者参考卡在 `phase7/lessons/`。

顺序：

1. 添加计时。
2. 测 baseline。
3. 复用 buffer。
4. 避免热路径分配。
5. 测试 batch size。
6. 打包 CLI。
7. ONNX Runtime C++ 已对齐后，再讨论 TensorRT。

Phase 6 对齐通过前，不要做优化。

起步验证命令：

```powershell
cmake -S phase7 -B build/phase7
cmake --build build/phase7 --config Release
.\build\phase7\Release\phase7_baseline_timing.exe
```

验收门槛：

```text
preprocess_ms:
inference_ms:
postprocess_ms:
total_ms:
```

需要记录的指标：

```text
preprocess_ms
inference_ms
postprocess_ms
total_ms
peak_memory_mb
batch_size
```
