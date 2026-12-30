# C++ practice: RAII

Resource Acquisition Is Initialization (RAII) ties a resource's lifetime to an object's lifetime. Standard library types such as `std::vector`, `std::string`, and smart pointers manage resources automatically.

```cpp
#include <fstream>
#include <iostream>

int main() {
    std::ofstream output("notes.txt");
    if (!output) {
        std::cerr << "Could not open notes.txt\n";
        return 1;
    }

    output << "Practising RAII in C++.\n";
} // output closes the file automatically
```

Prefer RAII types to manual `new`/`delete`. The destructor runs when the object leaves scope, including during exception unwinding.