# Phase 3：ONNX 导出与验证

目标：证明同一个输入下，PyTorch 和 ONNX Runtime 能产生一致输出。

本阶段每节课的学习者参考卡在 `phase3/lessons/`。

本阶段比较的是模型输入 tensor：

```text
preprocessed input [[1.0, 2.0, 3.0]]
```

不是业务 raw input。raw input 到 model input 的转换已经由 Phase 2 的 preprocess 负责，后续 Phase 6 会用 C++ 复现。

如果缺依赖，先安装：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' -m pip install -r requirements-ml.txt
```

按顺序运行：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/01_export_onnx.py
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/02_inspect_onnx.py
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/03_run_ort.py
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' phase3/04_compare_pytorch_onnx.py
```
