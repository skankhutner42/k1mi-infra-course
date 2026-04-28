import torch


class TinyClassifier(torch.nn.Module):
    """Phase 3 导出 ONNX 和对比输出时共用的模型定义。"""

    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(in_features=3, out_features=2)

    def forward(self, x):
        return self.linear(x)


def build_model():
    """构建 Phase 3 全程使用的确定性模型。"""

    torch.manual_seed(0)
    model = TinyClassifier()
    model.eval()
    return model
