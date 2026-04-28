import torch


class TinyModel(torch.nn.Module):
    """和第 1 节相同的微型模型。

    本节不是学习新模型。
    本节只验证一件事：输入值变了，输出值也会变。
    """

    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        return self.linear(x)


def main():
    torch.manual_seed(0)
    model = TinyModel()
    model.eval()

    # 给学习者的任务：
    # 修改这三个数字，重新运行，观察 y 会变化。
    x = torch.tensor([[10.0, 20.0, 30.0]])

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
