#include <iostream>
#include <string>
#include <variant>

using ParseResult = std::variant<int, std::string>;

ParseResult parse_small_positive(int value) {
    if (value <= 0) return std::string("value must be positive");
    if (value > 100) return std::string("value is too large");
    return value;
}

int main() {
    for (int input : {42, -3}) {
        ParseResult result = parse_small_positive(input);
        if (const auto* number = std::get_if<int>(&result))
            std::cout << "accepted: " << *number << '\n';
        else
            std::cout << "error: " << std::get<std::string>(result) << '\n';
    }
}
