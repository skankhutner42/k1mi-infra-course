# Phase 5：ONNX Runtime C++

目标：用 C++ 运行 ONNX 模型。

本阶段每节课的学习者参考卡在 `phase5/lessons/`。

本阶段故意从固定输入开始。不要在这里急着构建完整 preprocess/postprocess。
固定输入指的是 preprocess 后的模型输入 `[1.0, 2.0, 3.0]`，不是业务 raw input `[10.0, 20.0, 30.0]`。

需要 Phase 3 生成的文件：

```text
artifacts/tiny_classifier.onnx
```

C++ 依赖路径因机器而异。进入本阶段前，要把 ONNX Runtime 的 include/lib/bin 路径记录到本文件或 `AGENTS.md`。

构建命令大致如下：

```powershell
cmake -S phase5 -B build/phase5 -Donnxruntime_ROOT="C:/path/to/onnxruntime"
cmake --build build/phase5 --config Release
```

Windows 运行时注意：

- `phase5/CMakeLists.txt` 会把 `${onnxruntime_ROOT}/bin/onnxruntime.dll` 复制到可执行程序旁边。
- 请从仓库根目录运行可执行程序，这样相对路径 `artifacts/tiny_classifier.onnx` 才能解析正确。

示例：

```powershell
.\build\phase5\Release\ort_fixed_input.exe
```

验收门槛：

- 程序能加载 `artifacts/tiny_classifier.onnx`。
- 程序打印输出 shape `(1, 2)`。
- C++ 输出与 Python ONNX Runtime 输出在容差内一致。
