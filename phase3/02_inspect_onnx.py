from pathlib import Path

import onnx


ROOT = Path(__file__).resolve().parents[1]
ONNX_PATH = ROOT / "artifacts" / "tiny_classifier.onnx"


def shape_from_value_info(value_info):
    dims = []
    for dim in value_info.type.tensor_type.shape.dim:
        dims.append(dim.dim_value if dim.dim_value else "?")
    return dims


def main():
    model = onnx.load(ONNX_PATH)
    onnx.checker.check_model(model)

    print("model:", ONNX_PATH)

    print("\ninputs:")
    for item in model.graph.input:
        print(item.name, shape_from_value_info(item))

    print("\noutputs:")
    for item in model.graph.output:
        print(item.name, shape_from_value_info(item))


if __name__ == "__main__":
    main()

