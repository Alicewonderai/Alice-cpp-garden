#include <iostream>
#include <optional>
#include <string>

std::optional<int> find_score(const std::string& name) {
    if (name == "Alice") return 95;
    return std::nullopt;
}

int main() {
    if (const auto score = find_score("Alice"))
        std::cout << "Score: " << *score << '\n';
    else
        std::cout << "No score found\n";
}