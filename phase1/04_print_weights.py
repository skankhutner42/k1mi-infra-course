import torch


class TinyModel(torch.nn.Module):
    """用于观察参数的微型 Linear 模型。"""

    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        return self.linear(x)


def main():
    torch.manual_seed(0)
    model = TinyModel()
    model.eval()

    # Linear 层保存两个参数 tensor：
    #   weight: shape (out_features, in_features)
    #   bias:   shape (out_features,)
    #
    # 对这个模型来说：
    #   weight shape = (2, 3)
    #   bias shape   = (2,)
    print("linear.weight:")
    print(model.linear.weight)
    print("linear.weight shape:", tuple(model.linear.weight.shape))

    print("\nlinear.bias:")
    print(model.linear.bias)
    print("linear.bias shape:", tuple(model.linear.bias.shape))


if __name__ == "__main__":
    main()
