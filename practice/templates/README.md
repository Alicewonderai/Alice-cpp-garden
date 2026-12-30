# C++ practice: function templates

A function template lets the compiler generate type-specific versions when the function is used.

```cpp
#include <iostream>

template <typename T>
T larger(const T& left, const T& right) {
    return left < right ? right : left;
}

int main() {
    std::cout << larger(3, 8) << '\n';
    std::cout << larger(2.5, 1.7) << '\n';
}
```

The two arguments must support the comparison used by the function. Try strings, then define a small custom type with an appropriate comparison operation.