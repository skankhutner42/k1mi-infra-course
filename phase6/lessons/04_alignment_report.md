# Phase 6 / Task 4：生成对齐报告

## 本节你要学会什么

把对齐结果打印成稳定格式，方便每次修改后快速判断 PASS/FAIL。

## 你要输出什么

建议报告格式：

```text
raw_input_match:
preprocess_max_abs_diff:
logits_max_abs_diff:
class_id_match:
score_abs_diff:
final_pass:
```

## 你要理解什么

对齐报告不是装饰，它是迁移工作的验收工具。

## 你需要回答的问题

```text
报告里哪一项最能定位 preprocess 问题？
哪一项最能定位模型输出问题？
哪一项最能定位 postprocess 问题？
```

## 通过标准

报告能清楚显示每个边界是否通过，并给出最终 PASS/FAIL。

