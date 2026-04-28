# Phase 6 / Task 1：对齐 C++ preprocess

## 本节你要学会什么

迁移 pipeline 时，先不要急着端到端。先对齐 preprocess。

## 你要运行什么

通过 Phase 5 后，从仓库根目录运行：

```powershell
cmake -S phase6 -B build/phase6
cmake --build build/phase6 --config Release
.\build\phase6\Release\phase6_alignment.exe
```

## 你应该看到什么

关键输出：

```text
raw_input_match:
preprocess_max_abs_diff:
```

## 你要理解什么

`preprocess_max_abs_diff` 比较的是：

```text
Python golden preprocessed
C++ preprocess output
```

当前 preprocess 规则必须和 Python 完全一致：

```text
raw_input [10, 20, 30] -> 每个值除以 10 -> [1, 2, 3]
```

## 你需要回答的问题

```text
preprocess_max_abs_diff 是多少？
它接近 0 说明什么？
如果它不接近 0，优先检查哪条规则？
```

## 通过标准

C++ preprocess 与 Python golden 的预处理结果一致。
