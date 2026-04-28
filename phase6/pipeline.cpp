#include "pipeline.hpp"

#include <cmath>
#include <fstream>
#include <stdexcept>

namespace {

std::vector<float> parse_float_list(const std::string& value) {
    std::vector<float> values;
    size_t start = 0;

    while (start < value.size()) {
        size_t comma = value.find(',', start);
        std::string token = value.substr(start, comma - start);
        values.push_back(std::stof(token));
        if (comma == std::string::npos) {
            break;
        }
        start = comma + 1;
    }

    return values;
}

std::vector<int64_t> parse_int64_list(const std::string& value) {
    std::vector<int64_t> values;
    size_t start = 0;

    while (start < value.size()) {
        size_t comma = value.find(',', start);
        std::string token = value.substr(start, comma - start);
        values.push_back(std::stoll(token));
        if (comma == std::string::npos) {
            break;
        }
        start = comma + 1;
    }

    return values;
}

std::string after_equals(const std::string& line) {
    size_t pos = line.find('=');
    if (pos == std::string::npos) {
        throw std::runtime_error("bad golden line: " + line);
    }
    return line.substr(pos + 1);
}

bool starts_with(const std::string& text, const std::string& prefix) {
    return text.rfind(prefix, 0) == 0;
}

}  // namespace

std::vector<float> preprocess(const std::vector<float>& raw_input) {
    // 这里故意对齐 Phase 2 的 Python preprocess。
    // 规则是：normalized[i] = raw_input[i] / 10.0。
    std::vector<float> output;
    output.reserve(raw_input.size());

    for (float value : raw_input) {
        output.push_back(value / 10.0f);
    }

    return output;
}

ClassificationResult postprocess(const std::vector<float>& logits) {
    if (logits.empty()) {
        throw std::runtime_error("logits must not be empty");
    }

    int best_index = 0;
    float best_score = logits[0];

    for (int i = 1; i < static_cast<int>(logits.size()); ++i) {
        if (logits[i] > best_score) {
            best_index = i;
            best_score = logits[i];
        }
    }

    return {best_index, best_score};
}

GoldenData read_golden_file(const std::string& path) {
    std::ifstream file(path);
    if (!file) {
        throw std::runtime_error("打开 golden 文件失败: " + path);
    }

    GoldenData golden{};
    std::string line;

    while (std::getline(file, line)) {
        if (starts_with(line, "raw_input=")) {
            golden.raw_input = parse_float_list(after_equals(line));
        } else if (starts_with(line, "raw_input_shape=")) {
            golden.raw_input_shape = parse_int64_list(after_equals(line));
        } else if (starts_with(line, "preprocessed=")) {
            golden.preprocessed = parse_float_list(after_equals(line));
        } else if (starts_with(line, "preprocessed_shape=")) {
            golden.preprocessed_shape = parse_int64_list(after_equals(line));
        } else if (starts_with(line, "logits=")) {
            golden.logits = parse_float_list(after_equals(line));
        } else if (starts_with(line, "logits_shape=")) {
            golden.logits_shape = parse_int64_list(after_equals(line));
        } else if (starts_with(line, "class_id=")) {
            golden.class_id = std::stoi(after_equals(line));
        } else if (starts_with(line, "score=")) {
            golden.score = std::stof(after_equals(line));
        }
    }

    return golden;
}

float max_abs_diff(const std::vector<float>& a, const std::vector<float>& b) {
    if (a.size() != b.size()) {
        throw std::runtime_error("size mismatch in max_abs_diff");
    }

    float max_diff = 0.0f;
    for (size_t i = 0; i < a.size(); ++i) {
        float diff = std::fabs(a[i] - b[i]);
        if (diff > max_diff) {
            max_diff = diff;
        }
    }

    return max_diff;
}
