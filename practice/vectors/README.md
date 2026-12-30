# C++ practice: std::vector

`std::vector` is a resizable sequence container. Prefer it over manual dynamic arrays for ordinary collection work.

```cpp
#include <iostream>
#include <vector>

int main() {
    const std::vector<int> scores{82, 91, 76, 88};
    int total = 0;

    for (const int score : scores) {
        total += score;
    }

    const double average =
        static_cast<double>(total) / scores.size();
    std::cout << "Average: " << average << '\n';
}
```

## Practice
Add a score, calculate the maximum with `std::max_element`, and consider what should happen if the vector is empty before dividing.