# Phase 5 / Task 4：比较 C++ ORT 与 Python ORT

## 本节你要学会什么

C++ 能跑还不够，必须和 Python ONNX Runtime 输出对齐。

## 你要做什么

使用同一份输入：

```text
[1.0, 2.0, 3.0]  # preprocess 后的模型输入
```

比较：

```text
Python ONNX Runtime logits
C++ ONNX Runtime logits
```

## 你应该看到什么

对齐报告应包含：

```text
python_logits:
cpp_logits:
max_abs_diff:
PASS / FAIL
```

## 你要理解什么

如果同一输入下 C++ 和 Python ONNX Runtime 输出不一致，优先检查：

```text
input shape
input dtype
input name
模型文件路径
```

## 你需要回答的问题

```text
max_abs_diff 是多少？
是否小于容差？
```

## 通过标准

C++ ONNX Runtime 输出与 Python ONNX Runtime 输出在容差内一致。
