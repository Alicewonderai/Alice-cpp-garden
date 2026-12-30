# C++ practice: classes and invariants

A class can protect its data by exposing operations that preserve valid state.

```cpp
#include <stdexcept>

class Counter {
public:
    void increment() { ++value_; }

    int value() const { return value_; }

private:
    int value_ = 0;
};
```

The data member is private, so callers cannot assign arbitrary values directly. The `const` on `value()` documents that reading the counter does not modify it.

## Practice
Add a `reset()` method and a constructor that accepts an initial value. Decide whether negative initial values should be allowed.