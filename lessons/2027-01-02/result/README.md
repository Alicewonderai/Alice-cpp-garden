# Returning a value or an error with `std::variant`

`std::variant<T, E>` can represent one of several alternatives. This example uses `int` for success and `std::string` for an explanatory error.

Use `std::get_if<T>` when you want a pointer to an alternative only if it is active. `std::holds_alternative<T>` is another option when you only need a boolean check.

For larger applications, consider a dedicated result type or `std::expected` (C++23) when available. Choose a representation that makes failure handling hard to ignore.
