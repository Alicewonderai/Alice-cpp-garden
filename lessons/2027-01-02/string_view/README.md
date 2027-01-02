# `std::string_view`

`std::string_view` is a lightweight, non-owning view of character data. It is useful for read-only parameters when the caller owns the underlying storage.

```cpp
#include <iostream>
#include <string_view>

void print_label(std::string_view label) {
    std::cout << '[' << label << ']\\n';
}
```

Lifetime rule: never keep a view longer than the storage it refers to. A view does not extend the lifetime of a `std::string` or character array.
