from pathlib import Path

import torch

from tiny_classifier_model import build_model


ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts"
ONNX_PATH = ARTIFACTS / "tiny_classifier.onnx"


def main():
    ARTIFACTS.mkdir(exist_ok=True)

    model = build_model()

    # example_input 会告诉 ONNX exporter：模型输入 shape 和 dtype 是什么。
    # 注意：ONNX 模型接收的是已经 preprocess 后的 tensor，不是业务 raw_input。
    # Phase 2 的 raw_input [10, 20, 30] 会先变成 [[1, 2, 3]]。
    example_input = torch.tensor([[1.0, 2.0, 3.0]], dtype=torch.float32)

    torch.onnx.export(
        model,
        example_input,
        ONNX_PATH,
        input_names=["input"],
        output_names=["logits"],
        opset_version=17,
    )

    print("exported:", ONNX_PATH)


if __name__ == "__main__":
    main()
