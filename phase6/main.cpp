#include "pipeline.hpp"

#include <cmath>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

int main() {
    try {
        const std::string golden_path = "artifacts/tiny_classifier_golden.txt";
        GoldenData golden = read_golden_file(golden_path);

        bool raw_input_match =
            golden.raw_input_shape.size() == 1 &&
            golden.raw_input_shape[0] == static_cast<int64_t>(golden.raw_input.size());

        std::vector<float> cpp_preprocessed = preprocess(golden.raw_input);
        float preprocess_diff = max_abs_diff(cpp_preprocessed, golden.preprocessed);

        // Phase 6 后续真正接入后，模型输出应该来自 ONNX Runtime C++。
        // 这个起步程序先使用 golden logits，让学习者先验证 C++ preprocess/postprocess，
        // 不要一上来同时 debug ORT。
        std::vector<float> cpp_logits = golden.logits;
        float logits_diff = max_abs_diff(cpp_logits, golden.logits);

        ClassificationResult cpp_result = postprocess(cpp_logits);

        bool class_id_ok = cpp_result.class_id == golden.class_id;
        float score_abs_diff = std::fabs(cpp_result.score - golden.score);
        bool score_ok = score_abs_diff <= 1e-5f;
        bool final_pass =
            raw_input_match &&
            preprocess_diff <= 1e-6f &&
            logits_diff <= 1e-5f &&
            class_id_ok &&
            score_ok;

        std::cout << "raw_input_match: " << (raw_input_match ? "PASS" : "FAIL") << std::endl;
        std::cout << "preprocess_max_abs_diff: " << preprocess_diff << std::endl;
        std::cout << "logits_max_abs_diff: " << logits_diff << std::endl;
        std::cout << "class_id_match: " << (class_id_ok ? "PASS" : "FAIL") << std::endl;
        std::cout << "score_abs_diff: " << score_abs_diff << std::endl;
        std::cout << "final_pass: " << (final_pass ? "PASS" : "FAIL") << std::endl;

        if (final_pass) {
            return 0;
        }

        std::cerr << "FAIL: C++ pipeline 没有与 Python golden 对齐。" << std::endl;
        return 1;
    } catch (const std::exception& e) {
        std::cerr << "错误: " << e.what() << std::endl;
        return 1;
    }
}
