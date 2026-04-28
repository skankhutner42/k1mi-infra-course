"""检查本课程使用的 Python 环境。

运行：
    & 'C:/Users/big97/miniconda3/envs/ml/python.exe' scripts/check_python_env.py
"""

import importlib.util
import sys


def check_module(name: str) -> None:
    spec = importlib.util.find_spec(name)
    status = "OK" if spec is not None else "MISSING"
    print(f"{name}: {status}")


def main() -> None:
    print("python 解释器:", sys.executable)
    print("python 版本:", sys.version.split()[0])

    for module_name in ["torch", "numpy", "onnx", "onnxruntime"]:
        check_module(module_name)


if __name__ == "__main__":
    main()
