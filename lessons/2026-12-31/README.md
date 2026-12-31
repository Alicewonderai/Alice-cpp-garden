# December 31 — Maps

std::map stores key-value pairs ordered by key. Use it when you need efficient key lookup and ordered iteration.

~~~cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> visits;
    visits["library"] = 3;
    visits["cafe"] = 2;
    for (const auto& [place, count] : visits)
        std::cout << place << ": " << count << '\n';
}
~~~

This example uses structured bindings from C++17. Practice counting words with a map and compare it with unordered_map.