import torch


CLASS_NAMES = ["negative", "positive"]
FEATURE_SCALE = 10.0


class TinyClassifier(torch.nn.Module):
    """形状像分类器的微型模型。

    它输出两个数字。我们把这两个数字当成分类 logits：
      index 0 -> negative
      index 1 -> positive
    """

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
    """选择最大输出值对应的下标作为预测类别。"""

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

    print("raw_input:", raw_input)
    print("preprocessed x:", x)
    print("logits:", logits)
    print("result:", result)


if __name__ == "__main__":
    main()
