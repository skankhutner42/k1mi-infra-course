# Phase 6 / Task 2：对齐 C++ postprocess

## 本节你要学会什么

确认 C++ postprocess 和 Python postprocess 对同一份 logits 给出同样结果。

## 你要运行什么

继续运行：

```powershell
.\build\phase6\Release\phase6_alignment.exe
```

## 你应该看到什么

关键输出：

```text
class_id_match:
score_abs_diff:
```

## 你要理解什么

这一步暂时可以使用 golden logits。目的是先单独验证 postprocess，不和 ONNX Runtime 混在一起 debug。

## 你需要回答的问题

```text
class_id_match 是否 PASS？
score_abs_diff 是否在容差内？
```

## 通过标准

class id 一致，score 在容差内一致。
