# C++ practice: standard algorithms

The standard library algorithms express common operations clearly and work with iterator ranges.

```cpp
#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> values{7, 2, 9, 4, 1};
    std::sort(values.begin(), values.end());

    const auto found = std::find(values.begin(), values.end(), 4);
    if (found != values.end()) {
        std::cout << "Found: " << *found << '\n';
    }
}
```

## Practice
Use `std::count_if` to count even values and `std::transform` to create a second vector containing doubled values. Include the appropriate headers for each algorithm.