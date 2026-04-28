import torch


CLASS_NAMES = ["negative", "positive"]
FEATURE_SCALE = 10.0


class TinyClassifier(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        return self.linear(x)


def print_boundary(name, value):
    """debug 辅助函数：让 pipeline 的每个边界都能看见。"""

    print(f"\n--- {name} ---")
    print(value)
    if hasattr(value, "shape"):
        print("shape:", tuple(value.shape))


def preprocess(raw_input):
    print_boundary("raw input", raw_input)
    normalized = [value / FEATURE_SCALE for value in raw_input]
    print_boundary("normalize: each value / 10.0", normalized)
    x = torch.tensor([normalized], dtype=torch.float32)
    print_boundary("after preprocess", x)
    return x


def run_model(model, x):
    model.eval()
    with torch.no_grad():
        y = model(x)
    print_boundary("after model", y)
    return y


def postprocess(logits):
    scores = logits[0]
    class_id = int(torch.argmax(scores).item())
    score = float(scores[class_id].item())
    probabilities = torch.softmax(scores, dim=0)
    result = {
        "class_id": class_id,
        "class_name": CLASS_NAMES[class_id],
        "score": score,
        "score_kind": "max_logit_not_probability",
        "probability_for_class": float(probabilities[class_id].item()),
    }
    print_boundary("after postprocess", result)
    return result


def main():
    torch.manual_seed(0)
    model = TinyClassifier()

    raw_input = [10.0, 20.0, 30.0]
    x = preprocess(raw_input)
    logits = run_model(model, x)
    postprocess(logits)


if __name__ == "__main__":
    main()
