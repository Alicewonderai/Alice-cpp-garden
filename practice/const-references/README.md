# C++ practice: const references

A reference parameter avoids copying an object. Add `const` when the function only needs to read it.

```cpp
#include <iostream>
#include <string>

void greet(const std::string& name) {
    std::cout << "Hello, " << name << "!\n";
}

int main() {
    const std::string learner = "Alice";
    greet(learner);
}
```

Use a non-const reference when a function is intentionally expected to modify the caller's object. Use a value parameter when making a copy is cheap or ownership semantics call for it.