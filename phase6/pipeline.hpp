#pragma once

#include <cstdint>
#include <string>
#include <vector>

struct ClassificationResult {
    int class_id;
    float score;
};

struct GoldenData {
    std::vector<float> raw_input;
    std::vector<int64_t> raw_input_shape;
    std::vector<float> preprocessed;
    std::vector<int64_t> preprocessed_shape;
    std::vector<float> logits;
    std::vector<int64_t> logits_shape;
    int class_id;
    float score;
};

std::vector<float> preprocess(const std::vector<float>& raw_input);
ClassificationResult postprocess(const std::vector<float>& logits);
GoldenData read_golden_file(const std::string& path);
float max_abs_diff(const std::vector<float>& a, const std::vector<float>& b);
