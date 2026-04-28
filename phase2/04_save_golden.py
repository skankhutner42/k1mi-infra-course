import json
from pathlib import Path

import torch


CLASS_NAMES = ["negative", "positive"]
FEATURE_SCALE = 10.0
ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / "artifacts"


class TinyClassifier(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        return self.linear(x)


def preprocess(raw_input):
    normalized = [value / FEATURE_SCALE for value in raw_input]
    return torch.tensor([normalized], dtype=torch.float32)


def run_model(model, x):
    model.eval()
    with torch.no_grad():
        return model(x)


def postprocess(logits):
    scores = logits[0]
    class_id = int(torch.argmax(scores).item())
    score = float(scores[class_id].item())
    probabilities = torch.softmax(scores, dim=0)
    return {
        "class_id": class_id,
        "class_name": CLASS_NAMES[class_id],
        "score": score,
        "score_kind": "max_logit_not_probability",
        "probability_for_class": float(probabilities[class_id].item()),
    }


def main():
    torch.manual_seed(0)
    model = TinyClassifier()

    raw_input = [10.0, 20.0, 30.0]
    x = preprocess(raw_input)
    logits = run_model(model, x)
    result = postprocess(logits)

    ARTIFACTS.mkdir(exist_ok=True)
    json_output_path = ARTIFACTS / "tiny_classifier_golden.json"
    txt_output_path = ARTIFACTS / "tiny_classifier_golden.txt"

    # 这个 golden 文件会成为后续 C++ 对齐的参考答案。
    golden = {
        "contract": {
            "input_name": "input",
            "input_shape": [1, 3],
            "input_dtype": "float32",
            "output_name": "logits",
            "output_shape": [1, 2],
            "preprocess": "normalized[i] = raw_input[i] / 10.0",
            "postprocess": "class_id = argmax(logits[0]); score = max_logit",
        },
        "raw_input": raw_input,
        "raw_input_shape": [3],
        "preprocessed": x.tolist(),
        "preprocessed_shape": list(x.shape),
        "logits": logits.tolist(),
        "logits_shape": list(logits.shape),
        "result": result,
    }

    json_output_path.write_text(json.dumps(golden, indent=2), encoding="utf-8")

    # 早期 C++ 课程还不需要 JSON 库，所以额外保存一个简单的逐行文本文件。
    txt_output_path.write_text(
        "\n".join(
            [
                "input_name=input",
                "input_shape=1,3",
                "input_dtype=float32",
                "output_name=logits",
                "output_shape=1,2",
                "preprocess=normalized[i]=raw_input[i]/10.0",
                "postprocess=argmax(logits[0])",
                "raw_input=10.0,20.0,30.0",
                "raw_input_shape=3",
                "preprocessed=1.0,2.0,3.0",
                "preprocessed_shape=1,3",
                f"logits={logits[0][0].item()},{logits[0][1].item()}",
                "logits_shape=1,2",
                f"class_id={result['class_id']}",
                f"score={result['score']}",
                "score_kind=max_logit_not_probability",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    print("saved:", json_output_path)
    print("saved:", txt_output_path)
    print(json.dumps(golden, indent=2))


if __name__ == "__main__":
    main()
