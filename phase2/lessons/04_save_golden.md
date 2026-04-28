# Phase 2 / Task 4：保存 Python golden

## 本节你要学会什么

golden 是后续 C++ 对齐的参考答案。

以后迁移到 C++ 时，不是凭感觉判断对不对，而是比较：

```text
Python golden vs C++ output
```

## 你要运行什么

通过 Task 3 后，从仓库根目录运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase2/04_save_golden.py
```

## 你应该看到什么

关键输出：

```text
saved:
contract
raw_input
raw_input_shape
preprocessed
preprocessed_shape
logits
logits_shape
result
```

生成文件：

```text
artifacts/tiny_classifier_golden.json
artifacts/tiny_classifier_golden.txt
```

## 你要理解什么

golden 文件保存了 pipeline 的关键边界：

```text
inference contract
raw_input
preprocessed
logits
result
```

其中 inference contract 是后续 ONNX / C++ 都必须遵守的约定：

```text
input name
input shape
input dtype
output name
output shape
preprocess rule
postprocess rule
```

## 你需要回答的问题

```text
golden 文件为什么要保存 preprocessed 和 logits？
后面 C++ 对齐时可以用它检查哪些步骤？
为什么 ONNX 模型输入是 preprocessed tensor，而不是 raw_input？
```

## 通过标准

你能说明 golden 用来做 Python/C++ 分段对齐。
