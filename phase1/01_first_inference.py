import torch


class TinyModel(torch.nn.Module):
    """一个最小的 PyTorch 模型。

    现阶段只需要把它理解成一个函数：

        输入 x -> TinyModel -> 输出 y

    这个模型内部只有一层 Linear：
    - 输入每条数据有 3 个数字
    - 输出每条数据有 2 个数字
    """

    def __init__(self):
        super().__init__()

        # Linear 是最常见的神经网络层之一。
        #
        # in_features=3:
        #   每条输入数据必须有 3 个 float 数字。
        #
        # out_features=2:
        #   每条输出数据会变成 2 个 float 数字。
        #
        # 所以它的 shape 变化是：
        #   (batch, 3) -> (batch, 2)
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        # forward 定义了模型真正执行推理时做什么。
        #
        # 当我们写 model(x) 时，PyTorch 实际会调用这里：
        #   model(x) -> model.forward(x)
        return self.linear(x)


def main():
    # 固定随机种子。
    #
    # Linear 层的权重默认是随机初始化的。
    # 如果不固定 seed，每次运行输出 y 可能不同。
    # 固定 seed 后，方便我们后面做 Python / C++ 输出对齐。
    torch.manual_seed(0)

    # 创建模型对象。
    #
    # 现在不要纠结模型是怎么训练的。
    # 本节只关心一件事：模型可以接收输入 tensor，并产生输出 tensor。
    model = TinyModel()

    # 切换到推理模式。
    #
    # 有些层在训练和推理时行为不同，比如 Dropout / BatchNorm。
    # 虽然本例没有这些层，但生产推理代码里要养成这个习惯。
    model.eval()

    # 构造一条输入数据。
    #
    # 外层 [] 表示 batch 维度：这里 batch size = 1。
    # 内层 [1.0, 2.0, 3.0] 表示这一条样本有 3 个特征。
    #
    # 所以 x 的 shape 是：
    #   (1, 3)
    #
    # 含义是：
    #   1 条数据，每条数据 3 个数字。
    x = torch.tensor([[1.0, 2.0, 3.0]])

    # no_grad 表示不记录梯度。
    #
    # 训练时需要梯度，推理时不需要。
    # 推理代码加上 no_grad 可以减少内存占用，也更符合生产习惯。
    with torch.no_grad():
        # 这行就是一次完整的模型推理。
        #
        # 输入：
        #   x，shape = (1, 3)
        #
        # 输出：
        #   y，shape = (1, 2)
        y = model(x)

    # 打印输入 tensor 的值和 shape。
    #
    # 后面做推理迁移时，打印 shape 是最重要的 debug 手段之一。
    print("input x:")
    print(x)
    print("x shape:", tuple(x.shape))

    # 打印输出 tensor 的值和 shape。
    #
    # 现阶段不要解释 y 的业务含义。
    # 只需要确认：模型确实把 (1, 3) 的输入变成了 (1, 2) 的输出。
    print("\noutput y:")
    print(y)
    print("y shape:", tuple(y.shape))


if __name__ == "__main__":
    # Python 脚本入口。
    # 直接运行本文件时，会从 main() 开始执行。
    main()

