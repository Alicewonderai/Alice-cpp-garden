#!/usr/bin/env python3
"""Create or complete one dated, compile-ready daily lesson; safe to run more than once."""
from datetime import date, datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import argparse

LESSONS = [["Variables and types","C++ is statically typed. Use int for whole numbers, double for decimal values, and std::string for text.","#include <iostream>\n#include <string>\n\nint main() {\n    int age = 21;\n    double temperature = 24.5;\n    std::string name = \"Alice\";\n    std::cout << name << \" is \" << age << \"; temperature: \" << temperature << \" C\\n\";\n}","Add a Boolean variable and print its value."],["Decisions with if and else","Conditional statements select a block based on whether an expression evaluates to true.","#include <iostream>\n\nint main() {\n    int score = 78;\n    if (score >= 50) {\n        std::cout << \"Pass\\n\";\n    } else {\n        std::cout << \"Try again\\n\";\n    }\n}","Add an A-grade branch for scores of 90 or higher."],["Range-based for loops","A range-based for loop visits each element in a container without manual index management.","#include <iostream>\n#include <vector>\n\nint main() {\n    const std::vector<int> values{1, 2, 3, 4, 5};\n    for (int value : values) {\n        std::cout << value * value << '\\n';\n    }\n}","Print only the even values from a vector."],["Writing functions","Functions package reusable logic. A return type describes the kind of value returned to the caller.","#include <iostream>\n\nint square(int value) {\n    return value * value;\n}\n\nint main() {\n    std::cout << square(6) << '\\n';\n}","Write a function named cube that returns the cube of an integer."],["Vectors and aggregation","std::vector is a resizable sequence container. Its size() reports how many elements it holds.","#include <iostream>\n#include <vector>\n\nint main() {\n    const std::vector<int> scores{82, 91, 76, 88};\n    int total = 0;\n    for (int score : scores) total += score;\n    std::cout << \"Average: \" << static_cast<double>(total) / scores.size() << '\\n';\n}","Find and print the highest score in the vector."],["References","A reference is an alias for an existing object. Passing by reference lets a function modify its argument.","#include <iostream>\n\nvoid add_bonus(int& score) {\n    score += 5;\n}\n\nint main() {\n    int score = 80;\n    add_bonus(score);\n    std::cout << score << '\\n';\n}","Write a function that doubles an integer by reference."]]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=datetime.now(ZoneInfo("Asia/Tokyo")).date().isoformat())
    args = parser.parse_args()
    lesson_date = date.fromisoformat(args.date)
    title, explanation, example, challenge = LESSONS[lesson_date.toordinal() % len(LESSONS)]
    folder = Path("lessons") / args.date
    folder.mkdir(parents=True, exist_ok=True)
    source_path = folder / "example.cpp"
    notes_path = folder / "README.md"
    if not source_path.exists():
        source_path.write_text(example + "\n", encoding="utf-8")
    if not notes_path.exists():
        notes_path.write_text(
            f"# {title}\n\n**Date:** {args.date}\n\n{explanation}\n\n"
            f"## Example\n\nRun the accompanying `example.cpp` file.\n\n"
            f"## Practice challenge\n\n{challenge}\n\n"
            "## Reflection\n\nWrite down what you changed, what happened, and one question you still have.\n",
            encoding="utf-8",
        )
    print(f"Ensured lesson files in {folder}")
    print(f"Created {folder}")

if __name__ == "__main__":
    main()
