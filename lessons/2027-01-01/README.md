# January 1 — Standard algorithms and lambdas

**Date:** 2027-01-01

The C++ standard library provides reusable algorithms that work with iterator ranges. Instead of writing every loop manually, choose an algorithm that describes the operation you want.

## Example

The accompanying \`example.cpp\` demonstrates two algorithms:

- \`std::count_if\` counts elements that satisfy a condition.
- \`std::sort\` orders elements using a comparison function.

The small lambda expressions provide the condition and ordering rule.

Compile with C++17:

~~~bash
g++ -std=c++17 -Wall -Wextra -Wpedantic -Werror lessons/2027-01-01/example.cpp -o score-report
./score-report
~~~

## Key ideas

- \`begin()\` and \`end()\` describe the range an algorithm should process.
- A lambda is a small callable object that can be written close to where it is used.
- The comparison passed to \`std::sort\` defines the desired ordering.
- The example uses a descending comparison so the highest score appears first.

## Practice challenge

Change the program to count scores below 75, then sort the scores in ascending order. Add a second vector and compare the result.

## Reflection

Which parts of the program became shorter because of standard algorithms? When would a named function be clearer than a lambda?
