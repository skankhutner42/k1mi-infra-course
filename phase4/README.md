# Phase 4：C++ 基础（最小集）

目标：只学习推理代码需要的最小 C++。

本阶段每节课的学习者参考卡在 `phase4/lessons/`。

Windows 上推荐使用 Visual Studio Build Tools。打开 “Developer PowerShell for VS 2022” 后检查：

```powershell
cl
cmake --version
```

不要在普通 PowerShell 中运行这些检查，除非你已经手动配置好环境变量。

MSVC 编译示例：

```powershell
New-Item -ItemType Directory -Force artifacts
cl /std:c++17 /EHsc phase4\01_hello.cpp /Fe:artifacts\phase4_hello.exe
.\artifacts\phase4_hello.exe
```

如果使用 MinGW-w64 / MSYS2，可以检查：

```powershell
g++ --version
```

如果 `g++` 不可用，就使用 Visual Studio Developer PowerShell，或先安装 C++ 工具链。

g++ 编译示例：

```powershell
g++ phase4/01_hello.cpp -std=c++17 -O2 -o artifacts/phase4_hello.exe
.\artifacts\phase4_hello.exe
```

Phase 1-3 的验收门槛通过前，不要开始本阶段。
