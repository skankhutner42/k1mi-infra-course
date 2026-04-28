#include <onnxruntime_cxx_api.h>

#include <iostream>
#include <string>
#include <vector>

int main() {
    // 这是 ONNX Runtime C++ 的最小程序结构：
    //   Env -> Session -> Input Tensor -> Run -> Output Tensor
    //
    // 在 ONNX Runtime 路径配置好之前，不要让学习者修改这个文件。
    const std::wstring model_path = L"artifacts/tiny_classifier.onnx";

    Ort::Env env(ORT_LOGGING_LEVEL_WARNING, "phase5");
    Ort::SessionOptions session_options;
    session_options.SetIntraOpNumThreads(1);

    Ort::Session session(env, model_path.c_str(), session_options);
    Ort::AllocatorWithDefaultOptions allocator;

    // 这里喂给 ONNX Runtime 的是 preprocess 后的模型输入，
    // 对应 Phase 2 raw_input [10, 20, 30] 归一化后的 [1, 2, 3]。
    std::vector<float> input_data = {1.0f, 2.0f, 3.0f};
    std::vector<int64_t> input_shape = {1, 3};

    Ort::MemoryInfo memory_info = Ort::MemoryInfo::CreateCpu(
        OrtArenaAllocator,
        OrtMemTypeDefault
    );

    Ort::Value input_tensor = Ort::Value::CreateTensor<float>(
        memory_info,
        input_data.data(),
        input_data.size(),
        input_shape.data(),
        input_shape.size()
    );

    const char* input_names[] = {"input"};
    const char* output_names[] = {"logits"};

    auto output_tensors = session.Run(
        Ort::RunOptions{nullptr},
        input_names,
        &input_tensor,
        1,
        output_names,
        1
    );

    float* output_data = output_tensors.front().GetTensorMutableData<float>();
    auto output_shape_info = output_tensors.front().GetTensorTypeAndShapeInfo();
    std::vector<int64_t> output_shape = output_shape_info.GetShape();
    size_t output_count = output_shape_info.GetElementCount();

    std::cout << "output shape:";
    for (int64_t dim : output_shape) {
        std::cout << " " << dim;
    }
    std::cout << std::endl;

    std::cout << "output values:";
    for (size_t i = 0; i < output_count; ++i) {
        std::cout << " " << output_data[i];
    }
    std::cout << std::endl;

    return 0;
}
