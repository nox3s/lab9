#include <algorithm>
#include <array>
#include <cctype>
#include <iostream>
#include <map>
#include <ranges>
#include <set>
#include <sstream>
#include <string>
#include <vector>

#ifdef _WIN32
#include <windows.h>
#endif

// Задание 1. Подсчёт частоты слов.
void practice1() {
    std::string text =
        "Python это круто. Python прост. Python мощен!";
    std::cout << "Текст: " << text << "\n";

    // Латиница в нижний регистр; русские слова уже строчные.
    for (char& ch : text) {
        unsigned char symbol = static_cast<unsigned char>(ch);
        if (symbol < 128) {
            ch = std::ispunct(symbol) ? ' ' : std::tolower(symbol);
        }
    }

    std::map<std::string, int> frequencies;
    std::istringstream input(text);
    std::string word;
    while (input >> word) {
        ++frequencies[word];
    }

    std::string mostCommon;
    int maxCount = 0;
    for (const auto& [key, count] : frequencies) {
        std::cout << key << ": " << count << "\n";
        if (count > maxCount) {
            mostCommon = key;
            maxCount = count;
        }
    }
    if (!frequencies.empty()) {
        std::cout << "Самое частое: " << mostCommon
                  << " (" << maxCount << " раз)\n";
    }
}

int main(int argc, char* argv[]) {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8);
#endif
    std::string choice = argc > 1 ? argv[1] : "all";
    if (choice == "1" || choice == "all") {
        std::cout << "\nПрактика 1. Частота слов\n";
        practice1();
    }
    return 0;
}
