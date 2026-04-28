# Phase 7 / Task 1：添加阶段计时

## 本节你要学会什么

正确性通过后，才开始测性能。

先分别测：

```text
preprocess
inference
postprocess
total
```

## 你要运行什么

通过 Phase 6 后，从仓库根目录运行：

```powershell
cmake -S phase7 -B build/phase7
cmake --build build/phase7 --config Release
.\build\phase7\Release\phase7_baseline_timing.exe
```

## 你应该看到什么

关键输出：

```text
preprocess_ms:
inference_ms:
postprocess_ms:
total_ms:
```

## 你要理解什么

只看 total 不够。分阶段计时才能知道瓶颈在哪里。

## 你需要回答的问题

```text
哪个阶段耗时最大？
为什么要分开测 preprocess / inference / postprocess？
```

## 通过标准

能打印每个阶段的耗时。

