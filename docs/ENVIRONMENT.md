# 环境说明

本课程统一使用 conda 的 `ml` 环境，但在命令里直接写完整 Python 路径：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' --version
```

预期输出：

```text
Python 3.12.11
```

把 Python 依赖安装到这个环境：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' -m pip install -r requirements-ml.txt
```

检查环境：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' scripts/check_python_env.py
```

不要假设 `python` 或 `conda` 在 PowerShell 中可用。设置课程时，默认 PowerShell 中找不到裸 `conda`。

## 当前已验证状态

2026-04-27 检查结果：

```text
python 解释器: C:\Users\big97\miniconda3\envs\ml\python.exe
python 版本: 3.12.11
torch: OK
numpy: OK
onnx: MISSING
onnxruntime: OK
```

已尝试：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' -m pip install onnx
```

结果：

```text
304 秒后超时。
```

Phase 3 需要先安装 `onnx`，否则 ONNX 导出和检查脚本无法运行。

## C++ 工具链状态

2026-04-27 在普通 PowerShell 中检查：

```powershell
g++ --version
cl
cmake --version
```

结果：

```text
g++ 不在默认 PowerShell PATH 中。
cl 不在默认 PowerShell PATH 中。
cmake 不在默认 PowerShell PATH 中。
```

进入 Phase 4 前，需要安装或激活一个 C++ 工具链。可选：

- Visual Studio Developer PowerShell，使用 MSVC `cl`。
- MinGW-w64 / MSYS2，使用 `g++`。
- LLVM clang++。
