#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    const std::vector<int> temperatures{18, 20, 23, 17};
    std::vector<int> fahrenheit;
    fahrenheit.reserve(temperatures.size());
    std::transform(temperatures.begin(), temperatures.end(),
                   std::back_inserter(fahrenheit),
                   [](int celsius) { return celsius * 9 / 5 + 32; });
    for (int value : fahrenheit) std::cout << value << ' ';
    std::cout << '\n';
}
