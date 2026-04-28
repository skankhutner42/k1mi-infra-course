#include "pipeline.hpp"

#include <chrono>
#include <iostream>
#include <stdexcept>
#include <vector>

class Timer {
public:
    Timer() : start_(std::chrono::high_resolution_clock::now()) {}

    double elapsed_ms() const {
        auto end = std::chrono::high_resolution_clock::now();
        std::chrono::duration<double, std::milli> diff = end - start_;
        return diff.count();
    }

private:
    std::chrono::high_resolution_clock::time_point start_;
};

int main() {
    try {
        GoldenData golden = read_golden_file("artifacts/tiny_classifier_golden.txt");

        Timer total_timer;

        std::vector<float> cpp_preprocessed;
        {
            Timer timer;
            cpp_preprocessed = preprocess(golden.raw_input);
            std::cout << "preprocess_ms: " << timer.elapsed_ms() << std::endl;
        }

        std::vector<float> logits;
        {
            Timer timer;
            // 这里是 ONNX Runtime C++ inference 计时的占位。
            // 起步版本使用 golden logits，保证本课在没有接入 ORT 时也能运行。
            logits = golden.logits;
            std::cout << "inference_ms: " << timer.elapsed_ms() << std::endl;
        }

        ClassificationResult result{};
        {
            Timer timer;
            result = postprocess(logits);
            std::cout << "postprocess_ms: " << timer.elapsed_ms() << std::endl;
        }

        std::cout << "total_ms: " << total_timer.elapsed_ms() << std::endl;
        std::cout << "class_id: " << result.class_id << std::endl;
        std::cout << "score: " << result.score << std::endl;

        return 0;
    } catch (const std::exception& e) {
        std::cerr << "错误: " << e.what() << std::endl;
        return 1;
    }
}
