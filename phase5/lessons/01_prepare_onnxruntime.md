# Phase 5 / Task 1：准备 ONNX Runtime C++ 路径

## 本节你要学会什么

ONNX Runtime C++ 需要三类路径：

```text
include
lib
bin / dll
```

## 你要做什么

找到 ONNX Runtime C++ 包的位置，并记录：

```text
onnxruntime_ROOT
include path
lib path
bin path
```

## 你应该确认什么

目录里应该有类似：

```text
include/onnxruntime_cxx_api.h
lib/onnxruntime.lib
bin/onnxruntime.dll
```

## 你要理解什么

C++ 编译期需要 header 和 library；运行期还需要 dll。

## 你需要回答的问题

```text
onnxruntime_ROOT 是哪个目录？
include、lib、bin 分别在哪里？
```

## 通过标准

你能明确给出 ONNX Runtime C++ 的三个路径。

