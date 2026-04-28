# 环境安装清单

本文件按阶段列出需要准备的环境。

统一使用 conda `ml` 环境里的 Python：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe'
```

## 现在需要：Phase 1-3

Python 包：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' -m pip install torch numpy onnx onnxruntime
```

2026-04-27 检查到的当前状态：

```text
torch: OK
numpy: OK
onnxruntime: OK
onnx: MISSING
```

所以当前真正缺的是：

```powershell
& 'C:/Users/big97/miniconda3/envs/ml/python.exe' -m pip install onnx
```

如果 pip 很慢，换到能识别 conda 的 Anaconda Prompt 或 shell 中执行：

```powershell
conda install -n ml -c conda-forge onnx
```

## 后续需要：Phase 4

安装一个 C++ 编译工具链。

Windows 推荐：

- Visual Studio 2022 Build Tools
- 勾选 workload：Desktop development with C++
- 必要组件：
  - MSVC C++ compiler
  - Windows SDK
  - CMake tools for Windows

安装后打开 “Developer PowerShell for VS 2022”，检查：

```powershell
cl
cmake --version
```

2026-04-27 在普通 PowerShell 中的当前状态：

```text
cl: MISSING
cmake: MISSING
g++: MISSING
```

安装 Build Tools 或打开 Developer PowerShell 后，这个状态可能会变化。

另一个选择：

- MSYS2 / MinGW-w64，使用 `g++`

检查：

```powershell
g++ --version
cmake --version
```

## 后续需要：Phase 5-6

ONNX Runtime C++ 包。

你需要准备包含以下目录的包：

```text
onnxruntime/include
onnxruntime/lib
onnxruntime/bin
```

进入 Phase 5 前，把解压路径记录到 `AGENTS.md`。

未来构建命令大致如下：

```powershell
cmake -S phase5 -B build/phase5 -Donnxruntime_ROOT="C:/path/to/onnxruntime"
```

## 很后面才需要：Phase 7 TensorRT

现在不要安装 TensorRT，除非你已经有成熟的 NVIDIA GPU 开发环境。

TensorRT 通常需要：

- NVIDIA GPU
- 匹配的 NVIDIA driver
- CUDA Toolkit
- cuDNN，取决于 TensorRT 包
- TensorRT SDK

本课程必须先完成 ONNX Runtime CPU/C++ 对齐，再进入 TensorRT。

