#include <iostream>
#include <vector>

struct ClassificationResult {
    int class_id;
    float score;
};

ClassificationResult postprocess(const std::vector<float>& logits) {
    // 找到最大输出值的下标。
    // 这对应 Python 里的 torch.argmax(logits)。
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

int main() {
    std::vector<float> logits = {-0.8219f, 0.0526f};
    ClassificationResult result = postprocess(logits);

    std::cout << "class_id: " << result.class_id << std::endl;
    std::cout << "score: " << result.score << std::endl;

    return 0;
}
