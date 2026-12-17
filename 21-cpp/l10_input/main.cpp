#include <iostream>
#include <optional>
#include <stdexcept>
#include <string>

std::optional<int> parse(std::string text) {
    try {
        size_t used = 0;
        int n = std::stoi(text, &used);
        if (used != text.size()) {
            return std::nullopt;
        }
        return n;
    } catch (const std::exception&) {
        return std::nullopt;
    }
}

int main() {
    for (int i = 0; i < 2; i++) {
        std::string line;
        std::getline(std::cin, line);
        std::optional<int> n = parse(line);
        if (!n) {
            std::cout << "Not a number\n";
        } else {
            std::cout << *n * 2 << "\n";
        }
    }
    return 0;
}
