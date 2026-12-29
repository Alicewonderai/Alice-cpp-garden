#include <iostream>

void add_bonus(int& score) {
    score += 5;
}

int main() {
    int score = 80;
    add_bonus(score);
    std::cout << score << '\\n';
}
