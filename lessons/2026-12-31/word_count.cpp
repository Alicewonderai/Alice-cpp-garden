#include <iostream>
#include <map>
#include <sstream>
#include <string>

int main() {
    const std::string sentence = "learn a little learn a lot";
    std::istringstream input(sentence);
    std::map<std::string, int> counts;
    std::string word;
    while (input >> word) ++counts[word];
    for (const auto& [token, count] : counts)
        std::cout << token << ": " << count << '\n';
}