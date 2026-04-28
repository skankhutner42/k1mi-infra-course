# Phase 4 / Task 3：用 C++ 写 preprocess

## 本节你要学会什么

把 Python 的 preprocess 思路迁移到 C++：

```text
raw input -> normalize -> float buffer
```

## 你要运行什么

通过 Task 2 后，编译并运行：

```powershell
cl /std:c++17 /EHsc phase4\03_preprocess.cpp /Fe:artifacts\phase4_preprocess.exe
.\artifacts\phase4_preprocess.exe
```

或使用 g++：

```powershell
g++ phase4/03_preprocess.cpp -std=c++17 -O2 -o artifacts/phase4_preprocess.exe
.\artifacts\phase4_preprocess.exe
```

## 你应该看到什么

关键输出：

```text
tensor size: 3
tensor values: 1 2 3
```

## 你要理解什么

本节的 preprocess 要和 Phase 2 保持一致：

```text
raw_input [10, 20, 30]
-> 每个值除以 10
-> tensor values [1, 2, 3]
```

真实模型里 preprocess 可能做：

```text
resize
normalize
tokenize
padding
layout transform
```

## 你需要回答的问题

```text
preprocess 的输入是什么？
preprocess 的输出是什么？
C++ 里的归一化规则和 Python 是否一致？
```

## 通过标准

你能说明 C++ preprocess 对应 Python preprocess 的边界，并能复述当前归一化规则。
