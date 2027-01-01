#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    std::vector<int> scores{82, 91, 76, 88, 59, 95};

    const auto passing_count = std::count_if(
        scores.begin(), scores.end(),
        [](int score) { return score >= 75; }
    );

    std::sort(scores.begin(), scores.end(),
              [](int left, int right) { return left > right; });

    std::cout << "Passing scores: " << passing_count << '\n';
    std::cout << "Scores, highest first:";
    for (const int score : scores) {
        std::cout << ' ' << score;
    }
    std::cout << '\n';
    return 0;
}
