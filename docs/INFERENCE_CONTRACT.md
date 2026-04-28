# 推理契约

推理迁移不是只搬一段模型代码，而是要保证 Python、ONNX Runtime Python 和 ONNX Runtime C++ 遵守同一份契约。

本课程的最小契约是：

```text
raw_input: [10.0, 20.0, 30.0]
preprocess: normalized[i] = raw_input[i] / 10.0
model input name: input
model input shape: [1, 3]
model input dtype: float32
model output name: logits
model output shape: [1, 2]
postprocess: class_id = argmax(logits[0]); score = max_logit
score meaning: max logit, not probability
```

后续每次迁移、对齐或优化，都优先检查这份契约有没有被破坏。

常见破坏方式：

```text
raw_input 没有做同样的 normalize
把 raw_input 直接喂给 ONNX Runtime
shape 写成 [3] 而不是 [1, 3]
dtype 用了 float64 而不是 float32
input / output name 写错
把 max logit 当成 probability
```

