#include <iostream>
#include <cstdint>
#include <vector>

struct TensorBuffer {
    std::vector<float> data;
    std::vector<int64_t> shape;
};

int main() {
    // 在 C++ 推理代码里，tensor 的数据和 shape 经常分开保存。
    // data 是连续 float buffer；shape 描述这些数字应该如何解释。
    TensorBuffer input{
        {1.0f, 2.0f, 3.0f},
        {1, 3}
    };

    std::cout << "input size: " << input.data.size() << std::endl;
    std::cout << "input values:";
    for (float value : input.data) {
        std::cout << " " << value;
    }
    std::cout << std::endl;

    std::cout << "input shape:";
    for (int64_t dim : input.shape) {
        std::cout << " " << dim;
    }
    std::cout << std::endl;

    return 0;
}
