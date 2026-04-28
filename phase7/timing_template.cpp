#include <chrono>
#include <iostream>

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
    Timer total_timer;

    {
        Timer preprocess_timer;
        // TODO: 调用 preprocess。
        std::cout << "preprocess_ms: " << preprocess_timer.elapsed_ms() << std::endl;
    }

    {
        Timer inference_timer;
        // TODO: 调用 ONNX Runtime session.Run。
        std::cout << "inference_ms: " << inference_timer.elapsed_ms() << std::endl;
    }

    {
        Timer postprocess_timer;
        // TODO: 调用 postprocess。
        std::cout << "postprocess_ms: " << postprocess_timer.elapsed_ms() << std::endl;
    }

    std::cout << "total_ms: " << total_timer.elapsed_ms() << std::endl;
    return 0;
}
