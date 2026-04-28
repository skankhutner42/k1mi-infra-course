from pathlib import Path

import numpy as np
import onnxruntime as ort
import torch

from tiny_classifier_model import build_model


ROOT = Path(__file__).resolve().parents[1]
ONNX_PATH = ROOT / "artifacts" / "tiny_classifier.onnx"


def main():
    # 这里比较的是同一个模型输入 tensor，不是业务 raw_input。
    # raw_input -> preprocess 的规则已经在 Phase 2/6 单独对齐。
    x_np = np.array([[1.0, 2.0, 3.0]], dtype=np.float32)
    x_torch = torch.from_numpy(x_np)

    model = build_model()
    with torch.no_grad():
        torch_logits = model(x_torch).numpy()

    session = ort.InferenceSession(str(ONNX_PATH), providers=["CPUExecutionProvider"])
    ort_logits = session.run(["logits"], {"input": x_np})[0]

    diff = np.abs(torch_logits - ort_logits)
    max_abs_diff = float(diff.max())

    print("torch logits:")
    print(torch_logits)

    print("\nonnxruntime logits:")
    print(ort_logits)

    print("\nabs diff:")
    print(diff)
    print("max_abs_diff:", max_abs_diff)

    if max_abs_diff <= 1e-5:
        print("PASS: PyTorch and ONNX Runtime outputs match.")
    else:
        raise SystemExit("FAIL: output mismatch is too large.")


if __name__ == "__main__":
    main()
