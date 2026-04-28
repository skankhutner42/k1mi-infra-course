from pathlib import Path

import numpy as np
import onnxruntime as ort


ROOT = Path(__file__).resolve().parents[1]
ONNX_PATH = ROOT / "artifacts" / "tiny_classifier.onnx"


def main():
    session = ort.InferenceSession(str(ONNX_PATH), providers=["CPUExecutionProvider"])

    # ONNX Runtime 接收的是 preprocess 之后的模型输入 tensor。
    x = np.array([[1.0, 2.0, 3.0]], dtype=np.float32)
    outputs = session.run(["logits"], {"input": x})
    logits = outputs[0]

    print("preprocessed input x:")
    print(x)
    print("x shape:", x.shape)

    print("\nlogits:")
    print(logits)
    print("logits shape:", logits.shape)


if __name__ == "__main__":
    main()
