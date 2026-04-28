# Assessment Rubric

This document is for agents. It defines how to judge learner answers.

The structure is English-first for agent clarity. Chinese examples are intentionally preserved because the learner will usually answer in Chinese.

## Judgment Rules

- Judge only the current lesson objective.
- Do not require perfect terminology, but require correct meaning.
- If an answer is partially correct, state what is correct and ask for the missing part.
- Never replace an explicit judgment with vague phrases like "差不多" or "继续吧".

Every judgment should include:

```text
判断：通过 / 未通过
原因：
下一步：
```

## Phase 1 / Task 1: Shape Understanding

Questions:

```text
x shape: (1, 3) 里的 1 和 3 分别是什么意思？
y shape: (1, 2) 里的 1 和 2 分别是什么意思？
```

### Pass Criteria

Pass if the learner expresses these meanings:

- In `x`, `1` means batch size: one sample is being processed.
- In `x`, `3` means each sample has 3 input features.
- In `y`, `1` means the output still corresponds to one sample.
- In `y`, `2` means each sample has 2 output numbers.

Acceptable Chinese answer examples:

```text
1 是一次处理几条数据，3 是每条数据有几个数。
y 里的 1 还是一条数据，2 是模型给这条数据输出两个值。
```

```text
x 的 1 是 batch size，3 是每条样本 3 个特征。
y 的 1 是对应这一条样本，2 是每条样本输出两个数字。
```

### Fail Criteria

Do not pass if:

- The learner only says "这是 tensor 的形状" but cannot explain each dimension.
- The learner says `1` is the first input value.
- The learner says `3` is batch size for `x shape: (1, 3)`.
- The learner says `2` means two samples in `y shape: (1, 2)`.
- The learner cannot distinguish input feature count from output count.

### Repair Prompt

If the learner fails, guide with:

```text
先只看 x：
[[1.0, 2.0, 3.0]]

外面有一层列表，里面只有一条样本，所以 batch size = 1。
里面这条样本有 3 个数字，所以 feature 数 = 3。
```

Then ask again:

```text
那 y shape: (1, 2) 里的 1 和 2 分别是什么意思？
```

## Phase 1 / Task 2: Changing Input

### Pass Criteria

The learner must explain:

- The input is controlled by the line that constructs `x`.
- The model is not being trained in this lesson.
- The same model usually produces different outputs for different inputs.

### Fail Criteria

Do not pass if:

- The learner cannot find the input tensor line.
- The learner thinks the output changes because the model was trained.
- The learner only pastes output and does not answer where the input is set.

## Phase 1 Later Tasks

### Batch Size

Pass if:

- The learner says batch size is the number of samples sent into the model at once.
- The learner explains that when input batch becomes 2, output batch also becomes 2.

Fail if:

- The learner says batch size means the number of features in each sample.
- The learner memorizes the shape numbers but cannot explain their meaning.

### Model Parameters

Pass if:

- The learner explains that `weight` and `bias` are numeric tensors stored inside the model.
- The learner connects `weight shape: (2, 3)` with `in_features=3` and `out_features=2`.

Fail if:

- The learner thinks model parameters are input data.
- The learner cannot distinguish input shape from parameter shape.

## Phase 2: Pipeline

Pass if:

- The learner points to `preprocess`, `run_model`, and `postprocess` in code.
- The learner explains each function's input and output.
- The learner explains that current preprocess normalizes raw values: `[10, 20, 30] -> [1, 2, 3]`.
- The learner distinguishes `raw_input`, `preprocessed tensor`, `logits`, and `result`.
- The learner understands that max logit `score` is not a probability.
- The learner can name the inference contract fields: input name, input shape, input dtype, output name, output shape, preprocess rule, postprocess rule.
- The learner explains that the golden file is used for later Python/C++ alignment.

Fail if:

- The learner can run the script but cannot find pipeline boundaries.
- The learner treats raw input and model input as the same thing after preprocessing is introduced.
- The learner treats logits as the final business result.
- The learner says max logit score is a probability.
- The learner does not know why the golden file stores intermediate values.

Repair prompt:

```text
不要先看最终 result。
按 raw input -> preprocess -> model -> postprocess 的顺序逐段解释。
注意 raw_input 是 [10, 20, 30]，模型真正看到的是 [1, 2, 3]。
```

## Phase 3: ONNX

Pass if:

- The learner explains that ONNX export fixes input name, output name, shape, and dtype.
- The learner distinguishes raw input from preprocessed model input.
- The learner reads ONNX input/output metadata.
- The learner explains that ONNX Runtime Python no longer executes PyTorch `model(x)`.
- The learner explains `max_abs_diff` as the maximum absolute difference between two outputs.

Fail if:

- The learner thinks generating an `.onnx` file is enough to prove migration succeeded.
- The learner thinks ONNX Runtime accepts business raw input directly in this course.
- The learner cannot state input name / output name.
- The learner does not understand why PyTorch and ONNX Runtime numeric outputs must be compared.

Repair prompt:

```text
迁移不是看文件是否生成，而是看同一输入下输出是否一致。
```

## Phase 4: Minimal C++ Foundations

Pass if:

- The learner compiles and runs a C++ program.
- The learner explains that `std::vector<float>` stores contiguous data but does not store shape.
- The learner explains that C++ inference code must carry data and shape together.
- The learner explains which Python boundary the C++ preprocess/postprocess function corresponds to.
- The learner implements the same preprocess rule as Python: divide each raw value by 10.
- The learner explains that C++ reads the golden file to reuse the same input for alignment.

Fail if:

- The learner treats vector as a full tensor and ignores shape.
- The learner copies raw values directly and forgets the normalization rule.
- The learner cannot distinguish compile-time errors from runtime errors.
- The learner cannot explain why C++ reads the golden file.

Repair prompt:

```text
拆开两个概念：
data buffer 是数字数组；
shape 是额外记录的维度信息。
```

## Phase 5: ONNX Runtime C++

Pass if:

- The learner gives explicit ONNX Runtime C++ include/lib/bin paths.
- The learner explains the role of C++ session, input name, and output name.
- The learner constructs the `{1, 3}` input shape.
- The learner compares C++ ORT and Python ORT output error.

Fail if:

- The learner only says "程序能跑" but cannot explain input name, output name, or shape.
- The learner does not use the same input as Python.
- The learner does not know which boundary to check first when C++ output mismatches.

Repair prompt:

```text
先检查 input name、input shape、input dtype、model path。
不要先改 preprocess 或 postprocess。
```

## Phase 6: C++ Pipeline Alignment

Pass if:

- The learner aligns by boundary: raw input, preprocess, logits, postprocess.
- The learner explains `preprocess_max_abs_diff`, `logits_max_abs_diff`, and `score_abs_diff`.
- The learner treats the stable alignment report as the required correctness gate before optimization.
- The learner can use the alignment report to locate the first mismatch.

Fail if:

- The learner only checks final class id and ignores intermediate boundaries.
- The learner mistakes a preprocess error for a model error.
- The learner cannot explain alignment report metrics.

Repair prompt:

```text
找第一处不一致：
raw_input -> preprocessed -> logits -> result
第一处不一致的位置就是优先 debug 的位置。
```

## Phase 7: Optimization and Deployment

Pass if:

- The learner confirms correctness before optimizing performance.
- The learner separately explains preprocess, inference, postprocess, and total timing.
- The learner explains how batch size affects latency and throughput.
- The learner explains that batch behavior depends on the ONNX input shape contract.
- The learner explains TensorRT prerequisites.
- The learner states which files the CLI needs at runtime.

Fail if:

- The learner starts optimization before alignment passes.
- The learner only looks at `total_ms` and ignores stage timing.
- The learner thinks TensorRT can fix preprocess / shape / postprocess mistakes.
- The learner cannot explain model file path and working directory requirements for deployment.

Repair prompt:

```text
优化顺序固定为：
正确性对齐 -> baseline 计时 -> 定位瓶颈 -> 小步优化 -> 重新验收。
```
