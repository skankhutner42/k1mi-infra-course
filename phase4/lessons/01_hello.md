# Phase 4 / Task 1：编译运行最小 C++ 程序

## 本节你要学会什么

你要先确认自己能编译并运行一个 C++ CLI 程序。

本节不涉及模型，不涉及 ONNX Runtime。

## 你要运行什么

参考 `phase4/README.md`，使用 MSVC 或 g++ 编译：

```powershell
cl /std:c++17 /EHsc phase4\01_hello.cpp /Fe:artifacts\phase4_hello.exe
.\artifacts\phase4_hello.exe
```

或：

```powershell
g++ phase4/01_hello.cpp -std=c++17 -O2 -o artifacts/phase4_hello.exe
.\artifacts\phase4_hello.exe
```

## 你应该看到什么

关键输出：

```text
hello from C++ inference course
```

## 你要理解什么

C++ 推理代码最终也是一个可执行程序。先能编译运行，再谈模型推理。

## 你需要回答的问题

```text
你运行出来的可执行文件路径是什么？
程序打印了什么？
```

## 通过标准

你能编译并运行 `phase4/01_hello.cpp`。

