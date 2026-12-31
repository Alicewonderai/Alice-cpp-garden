#include <iostream>
#include <memory>
#include <string>

int main() {
    auto message = std::make_unique<std::string>("Keep learning!");
    std::cout << *message << '\n';
    auto moved_message = std::move(message);
    if (!message) std::cout << "Ownership moved safely.\n";
    std::cout << *moved_message << '\n';
}