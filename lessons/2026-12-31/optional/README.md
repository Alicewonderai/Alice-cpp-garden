# C++ lesson: std::optional

std::optional<T> represents a value that may or may not be present. It is useful when a function can legitimately have no result.

~~~cpp
#include <optional>
#include <string>

std::optional<int> parse_small_number(const std::string& text) {
    if (text == "one") return 1;
    if (text == "two") return 2;
    return std::nullopt;
}
~~~

Check has_value() or use the optional in a conditional before accessing the value. Calling value() on an empty optional throws std::bad_optional_access.

Practice: write a lookup function that returns an optional rating when a book title exists.