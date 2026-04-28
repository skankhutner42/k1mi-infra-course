#include <iostream>
#include <vector>

const float FEATURE_SCALE = 10.0f;

std::vector<float> preprocess(const std::vector<float>& raw_input) {
    // 这里对应 Python 里的 preprocess：
    //   raw_input -> normalize -> float tensor buffer
    //
    // 本课程使用一个很小的规则来模拟真实预处理：
    //   normalized[i] = raw_input[i] / 10.0
    //
    // 真实模型里 preprocess 可能会做图像 resize、像素归一化、文本 tokenize、序列 padding。
    std::vector<float> tensor;
    tensor.reserve(raw_input.size());

    for (float value : raw_input) {
        tensor.push_back(value / FEATURE_SCALE);
    }

    return tensor;
}

int main() {
    std::vector<float> raw_input = {10.0f, 20.0f, 30.0f};
    std::vector<float> tensor = preprocess(raw_input);

    std::cout << "tensor size: " << tensor.size() << std::endl;
    std::cout << "tensor values:";
    for (float value : tensor) {
        std::cout << " " << value;
    }
    std::cout << std::endl;

    return 0;
}
