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

// Задание 2. Поиск уникальных IP.
std::array<int, 4> ipKey(const std::string& ip) {
    std::array<int, 4> parts{};
    std::istringstream input(ip);
    char dot;
    input >> parts[0] >> dot >> parts[1] >> dot
          >> parts[2] >> dot >> parts[3];
    return parts;
}

void practice2() {
    std::vector<std::string> ips = {
        "192.168.1.1", "10.0.0.5", "192.168.1.1",
        "172.16.0.1", "10.0.0.5", "8.8.8.8"
    };
    std::set<std::string> unique(ips.begin(), ips.end());
    std::vector<std::string> result(unique.begin(), unique.end());

    // Числовая сортировка по октетам, как в Python.
    std::sort(result.begin(), result.end(),
              [](const auto& a, const auto& b) {
                  return ipKey(a) < ipKey(b);
              });
    std::cout << "Уникальные IP:\n";
    for (const auto& ip : result) {
        std::cout << ip << "\n";
    }
}

// Задание 3. Первые 10 чисел Фибоначчи.
void practice3() {
    long long a = 0, b = 1;
    std::cout << "Первые 10 чисел Фибоначчи:\n";
    for (int i = 0; i < 10; ++i) {
        std::cout << a << " ";
        long long next = a + b;
        a = b;
        b = next;
    }
    std::cout << "\n";
}

// Задание 4. Вариант 5. Ленивый диапазон чётных чисел.
auto evenNumbers(int start, int end) {
    // iota не формирует вектор, filter проверяет при обходе.
    long long first = start;
    long long last = start <= end
                         ? static_cast<long long>(end) + 1
                         : first;
    return std::views::iota(first, last)
           | std::views::filter([](long long number) {
                 return number % 2 == 0;
             });
}

void practice4(int start = -3, int end = 10) {
    std::cout << "Чётные числа от " << start
              << " до " << end << ":\n";
    for (long long number : evenNumbers(start, end)) {
        std::cout << number << " ";
    }
    std::cout << "\n";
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
    if (choice == "2" || choice == "all") {
        std::cout << "\nПрактика 2. Уникальные IP\n";
        practice2();
    }
    if (choice == "3" || choice == "all") {
        std::cout << "\nПрактика 3. Фибоначчи\n";
        practice3();
    }
    if (choice == "4" || choice == "all") {
        std::cout << "\nПрактика 4. Вариант 5: чётные числа\n";
        try {
            if (choice == "4" && argc == 4) {
                practice4(std::stoi(argv[2]), std::stoi(argv[3]));
            } else {
                practice4();
            }
        } catch (const std::exception&) {
            std::cerr << "Некорректный диапазон.\n";
            return 1;
        }
    }
    return 0;
}
