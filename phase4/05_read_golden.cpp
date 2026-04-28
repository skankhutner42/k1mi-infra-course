#include <fstream>
#include <iostream>
#include <string>
#include <vector>

std::vector<float> parse_float_list(const std::string& line, const std::string& key) {
    std::vector<float> values;
    const std::string prefix = key + "=";

    if (line.rfind(prefix, 0) != 0) {
        return values;
    }

    std::string rest = line.substr(prefix.size());
    size_t start = 0;
    while (start < rest.size()) {
        size_t comma = rest.find(',', start);
        std::string token = rest.substr(start, comma - start);
        values.push_back(std::stof(token));
        if (comma == std::string::npos) {
            break;
        }
        start = comma + 1;
    }

    return values;
}

int main() {
    // 这个文件由 Phase 2 生成。
    // 它是逐行文本格式，所以早期 C++ 课程不需要引入 JSON 库。
    const std::string path = "artifacts/tiny_classifier_golden.txt";

    std::ifstream file(path);
    if (!file) {
        std::cerr << "打开文件失败: " << path << std::endl;
        std::cerr << "请先运行 phase2/04_save_golden.py" << std::endl;
        return 1;
    }

    std::string line;
    while (std::getline(file, line)) {
        std::vector<float> raw_input = parse_float_list(line, "raw_input");
        if (!raw_input.empty()) {
            std::cout << "raw_input size: " << raw_input.size() << std::endl;
            std::cout << "raw_input values:";
            for (float value : raw_input) {
                std::cout << " " << value;
            }
            std::cout << std::endl;
        }
    }

    return 0;
}
