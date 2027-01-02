#include <iostream>
#include <string>
#include <string_view>

void print_label(std::string_view label) {
    std::cout << '[' << label << "]\n";
}

int main() {
    const std::string owned = "Alice's notes";
    print_label(owned);
    print_label("C++ garden");
}
