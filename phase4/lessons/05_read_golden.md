# Phase 4 / Task 5：读取 Python golden

## 本节你要学会什么

C++ 要读取 Python 生成的 golden 文件，后面才能做对齐。

## 你要运行什么

通过 Task 4 后，先确认 Phase 2 已生成：

```text
artifacts/tiny_classifier_golden.txt
```

然后编译并运行：

```powershell
cl /std:c++17 /EHsc phase4\05_read_golden.cpp /Fe:artifacts\phase4_read_golden.exe
.\artifacts\phase4_read_golden.exe
```

或使用 g++：

```powershell
g++ phase4/05_read_golden.cpp -std=c++17 -O2 -o artifacts/phase4_read_golden.exe
.\artifacts\phase4_read_golden.exe
```

## 你应该看到什么

关键输出：

```text
raw_input size: 3
raw_input values:
```

## 你要理解什么

golden 文件是 Python 侧的参考答案。C++ 读取同一份输入，才能做公平对齐。

## 你需要回答的问题

```text
C++ 从 golden 文件读到了什么？
为什么后面不能随便换输入？
```

## 通过标准

你能说明 C++ 后续会使用 Python golden 里的同一份输入做对齐。

