#include <algorithm>
#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string s = "Codespaces";
    std::cout << s.size() << "\n";
    std::cout << s[0] << "\n";
    std::string upper = s;
    std::transform(upper.begin(), upper.end(), upper.begin(), [](unsigned char c) { return std::toupper(c); });
    std::cout << upper << "\n";
    std::cout << s + "!" << "\n";
    std::cout << std::boolalpha << (s.find("th") != std::string::npos) << "\n";
    std::cout << s.substr(1, 3) << "\n";
    return 0;
}
