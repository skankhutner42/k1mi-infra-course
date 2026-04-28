# Phase 2 / Task 3：打印 pipeline 边界

## 本节你要学会什么

推理 debug 时，不要只看最终结果。要看每个边界：

```text
raw input
after preprocess
after model
after postprocess
```

## 你要运行什么

通过 Task 2 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/03_debug_boundaries.py
```

## 你应该看到什么

输出中会出现：

```text
--- raw input ---
--- normalize: each value / 10.0 ---
--- after preprocess ---
--- after model ---
--- after postprocess ---
```

## 你要理解什么

每个边界都对应一种数据形态：

```text
raw input: Python list
normalize: Python list，每个值除以 10.0
after preprocess: tensor，模型真正接收的数据
after model: logits tensor
after postprocess: dict result
```

## 你需要回答的问题

```text
进模型前的数据是什么？
出模型后的数据是什么？
最终 result 是在哪一步生成的？
```

## 通过标准

你能区分 raw input、preprocessed tensor、logits、result。
