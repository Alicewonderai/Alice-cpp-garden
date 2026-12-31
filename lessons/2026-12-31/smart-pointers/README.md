# C++ lesson: smart pointers

Smart pointers express ownership and manage object lifetime.

- unique_ptr represents exclusive ownership.
- shared_ptr represents shared ownership.
- weak_ptr observes a shared object without extending its lifetime.

Prefer unique_ptr unless shared ownership is actually required.

~~~cpp
#include <memory>
#include <string>

int main() {
    auto title = std::make_unique<std::string>("Alice's notes");
    title->append(" — C++");
}
~~~

The object is destroyed automatically when the unique pointer leaves scope. Avoid manually calling delete on memory managed by a smart pointer.