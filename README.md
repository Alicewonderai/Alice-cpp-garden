# 💠 Alice's C++ Garden

[![Daily lesson](https://github.com/Alicewonderai/Alice-cpp-garden/actions/workflows/daily-lesson.yml/badge.svg)](https://github.com/Alicewonderai/Alice-cpp-garden/actions/workflows/daily-lesson.yml)

A hands-on C++ learning space for the language, standard library, algorithms, object-oriented design, and small systems concepts.

## 🌷 Start here

- [Example lesson · 2 January 2027](lessons/2027-01-02/README.md)
- [Lesson archive](lessons/)
- [Practice exercises](practice/)

## Compile and run an example

From the repository root:

~~~bash
g++ -std=c++20 -Wall -Wextra -Werror lessons/2027-01-02/example.cpp -o /tmp/alice-cpp-example
/tmp/alice-cpp-example
~~~

The daily workflow compiles the generated example with warnings treated as errors and checks that it runs and produces output.

## How this garden grows

- Prefer standard-library solutions when they make code clearer.
- Make ownership and lifetime visible.
- Use small functions and meaningful names.
- Compile with warnings enabled and understand each warning.

This is a learning journal: each example is a step toward stronger C++ foundations.
