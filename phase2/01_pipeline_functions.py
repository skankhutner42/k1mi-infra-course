import torch


FEATURE_SCALE = 10.0


class TinyModel(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        return self.linear(x)


def preprocess(raw_input):
    """把原始 Python 输入转换成模型需要的 tensor shape。

    raw_input:
        [10.0, 20.0, 30.0]

    输出 tensor：
        shape (1, 3)
        value [[1.0, 2.0, 3.0]]
    """

    normalized = [value / FEATURE_SCALE for value in raw_input]
    return torch.tensor([normalized], dtype=torch.float32)


def run_model(model, x):
    """执行一次模型推理。"""

    model.eval()
    with torch.no_grad():
        return model(x)


def postprocess(y):
    """把模型原始输出转换成简单 Python 结果。

    现在只返回原始数字列表。
    后面会把这里改成 class id / score。
    """

    return y.tolist()


def main():
    torch.manual_seed(0)
    model = TinyModel()

    raw_input = [10.0, 20.0, 30.0]
    x = preprocess(raw_input)
    y = run_model(model, x)
    result = postprocess(y)

    print("raw_input:", raw_input)
    print("preprocess rule: each value /", FEATURE_SCALE)
    print("preprocessed x:", x)
    print("x shape:", tuple(x.shape))
    print("raw model output y:", y)
    print("y shape:", tuple(y.shape))
    print("postprocess result:", result)


if __name__ == "__main__":
    main()
