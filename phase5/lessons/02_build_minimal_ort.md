# Phase 5 / Task 2：构建最小 ONNX Runtime C++ 程序

## 本节你要学会什么

使用 CMake 构建一个能加载 ONNX Runtime 的 C++ 程序。

## 你要运行什么

通过 Task 1 后，从仓库根目录运行：

```powershell
cmake -S phase5 -B build/phase5 -Donnxruntime_ROOT="C:/path/to/onnxruntime"
cmake --build build/phase5 --config Release
```

把 `C:/path/to/onnxruntime` 替换成你的实际路径。

## 你应该看到什么

构建成功，生成：

```text
ort_fixed_input.exe
```

Windows 下可执行程序旁边应该有：

```text
onnxruntime.dll
```

## 你要理解什么

这一步只验证 C++ 项目能正确链接 ONNX Runtime。

## 你需要回答的问题

```text
构建生成的 exe 在哪里？
onnxruntime.dll 有没有复制到 exe 旁边？
```

## 通过标准

CMake 构建成功，并且可执行文件生成。
