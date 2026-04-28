import torch


class TinyModel(torch.nn.Module):
    """Linear 模型的 shape 变化：(batch, 3) -> (batch, 2)。"""

    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        return self.linear(x)


def main():
    torch.manual_seed(0)
    model = TinyModel()
    model.eval()

    # 这个输入的 batch size = 2。
    #
    # 这里有两行：
    #   row 0 = [1.0, 2.0, 3.0]
    #   row 1 = [4.0, 5.0, 6.0]
    #
    # 每一行仍然有 3 个特征，所以 x shape 是 (2, 3)。
    x = torch.tensor(
        [
            [1.0, 2.0, 3.0],
            [4.0, 5.0, 6.0],
        ]
    )

    with torch.no_grad():
        y = model(x)

    print("input x:")
    print(x)
    print("x shape:", tuple(x.shape))

    print("\noutput y:")
    print(y)
    print("y shape:", tuple(y.shape))


if __name__ == "__main__":
    main()
