"""Лабораторная работа № 9. Продвинутые структуры данных."""

import re
import runpy
import sys
from collections.abc import Iterable, Iterator
from ipaddress import IPv4Address
from math import isqrt
from pathlib import Path
from typing import TypeVar

T = TypeVar("T")
TASK4_PATH = Path(__file__).with_name("task4.py")
LOG_PATH = Path(__file__).with_name("logs.txt")


# ПРАКТИКА. Задание 1. Подсчёт частоты слов.
def split_words(text: str) -> list[str]:
    return re.findall(r"[^\W_]+", text.lower())


def word_frequency(text: str) -> dict[str, int]:
    words = split_words(text)
    return {word: words.count(word) for word in sorted(set(words))}


def practice_1() -> None:
    text = "Python это круто. Python прост. Python мощен!"
    frequencies = word_frequency(text)
    print("Текст:", text)
    print("Словарь частот:", frequencies)
    if frequencies:
        most_common = max(frequencies, key=frequencies.get)
        count = frequencies[most_common]
        print(f"Самое частое: {most_common} ({count} раз)")
    else:
        print("В тексте нет слов.")


# ПРАКТИКА. Задание 2. Поиск уникальных IP.
def unique_ips(ips: list[str]) -> list[str]:
    return sorted(set(ips), key=IPv4Address)


def practice_2() -> None:
    ips = [
        "192.168.1.1",
        "10.0.0.5",
        "192.168.1.1",
        "172.16.0.1",
        "10.0.0.5",
        "8.8.8.8",
    ]
    print("Уникальные IP:")
    for ip in unique_ips(ips):
        print(ip)


# ПРАКТИКА. Задание 3. Бесконечный генератор Фибоначчи.
def fibonacci() -> Iterator[int]:
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def practice_3() -> None:
    fib = fibonacci()
    print("Первые 10 чисел Фибоначчи:")
    for _ in range(10):
        print(next(fib), end=" ")
    print()


# ГРУППОВОЕ ЗАДАНИЕ 4. Вариант 5 — генератор чётных чисел.
def practice_4(*, example: bool = False) -> None:
    # Скрипт запрашивает границы сразу при запуске.
    if not example:
        runpy.run_path(str(TASK4_PATH), run_name="__main__")
        return

    # Для общего показа передаём готовые ответы только в task4.py.
    answers = iter(("-3", "10"))

    def example_input(prompt: str) -> str:
        value = next(answers)
        print(prompt, value)
        return value

    runpy.run_path(
        str(TASK4_PATH), run_name="__main__", init_globals={"input": example_input}
    )


# САМОСТОЯТЕЛЬНАЯ РАБОТА. Задание 1. Инвентарь.
def add_product(stock: dict[str, int], name: str, amount: int) -> None:
    if not name.strip() or amount <= 0:
        raise ValueError("Введите название и положительное количество.")
    stock[name] = stock.get(name, 0) + amount


def remove_product(stock: dict[str, int], name: str) -> bool:
    if name not in stock:
        return False
    del stock[name]
    return True


def update_quantity(
    stock: dict[str, int], name: str, amount: int
) -> bool:
    if amount < 0:
        raise ValueError("Количество не может быть отрицательным.")
    if name not in stock:
        return False
    stock[name] = amount
    return True


def independent_1() -> None:
    stock = {"Карандаши": 10, "Тетради": 5}
    print("Исходный инвентарь:", stock)
    add_product(stock, "Ручки", 8)
    print("Добавление ручек:", stock)
    update_quantity(stock, "Тетради", 12)
    print("Обновление тетрадей:", stock)
    remove_product(stock, "Карандаши")
    print("Удаление карандашей:", stock)


# САМОСТОЯТЕЛЬНАЯ РАБОТА. Задание 2. Пересечение текстов.
def common_words(text1: str, text2: str) -> set[str]:
    words1 = {word for word in split_words(text1)}
    words2 = {word for word in split_words(text2)}
    return words1 & words2


def independent_2() -> None:
    text1 = "Python и C++ — языки программирования."
    text2 = "Python удобен для программирования."
    print("Текст 1:", text1)
    print("Текст 2:", text2)
    print("Общие слова:", ", ".join(sorted(common_words(text1, text2))))


# САМОСТОЯТЕЛЬНАЯ РАБОТА. Задание 3. Разбиение на части.
def batch_generator(
    iterable: Iterable[T], size: int
) -> Iterator[list[T]]:
    if size <= 0:
        raise ValueError("Размер части должен быть больше нуля.")
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch


def independent_3() -> None:
    numbers = list(range(1, 11))
    print("Исходный список:", numbers)
    print("Размер части: 3")
    for batch in batch_generator(numbers, 3):
        print(batch)


# САМОСТОЯТЕЛЬНАЯ РАБОТА. Задание 4. Инверсия словаря.
def invert_dict(data: dict[str, int]) -> dict[int, list[str]]:
    return {
        value: [key for key, current in data.items() if current == value]
        for value in sorted(set(data.values()))
    }


def independent_4() -> None:
    data = {"Анна": 5, "Иван": 4, "Мария": 5}
    print("Исходный словарь:", data)
    print("Инвертированный словарь:", invert_dict(data))


# САМОСТОЯТЕЛЬНАЯ РАБОТА. Задание 5. Анализ логов.
def analyze_logs(path: Path) -> tuple[set[str], dict[str, int]]:
    ips: set[str] = set()
    requests: dict[str, int] = {}
    with path.open(encoding="utf-8") as file:
        for line in file:
            # Принимаем формат IP STATUS и формат [IP] [STATUS].
            parts = line.replace("[", "").replace("]", "").split()
            if len(parts) != 2:
                continue
            ip, status = parts
            try:
                IPv4Address(ip)
            except ValueError:
                continue
            if (
                len(status) != 3
                or not status.isascii()
                or not status.isdigit()
            ):
                continue
            ips.add(ip)
            requests.setdefault(ip, 0)
            if status == "200":
                requests[ip] += 1
    return ips, requests


def independent_5() -> None:
    ips, requests = analyze_logs(LOG_PATH)
    print("Уникальные IP и количество запросов со статусом 200:")
    for ip in unique_ips(list(ips)):
        print(f"{ip}: {requests[ip]}")


# САМОСТОЯТЕЛЬНАЯ РАБОТА. Задание 6. Генератор простых чисел.
def prime_generator() -> Iterator[int]:
    number = 2
    while True:
        # Достаточно проверить делители до квадратного корня.
        if all(number % d != 0 for d in range(2, isqrt(number) + 1)):
            yield number
        number += 1


def independent_6() -> None:
    primes = prime_generator()
    print("Первые 20 простых чисел:")
    print(" ".join(str(next(primes)) for _ in range(20)))


# Меню для запуска всех заданий без комментирования кода.
TASKS = {
    "1": ("Практика 1. Частота слов", practice_1),
    "2": ("Практика 2. Уникальные IP", practice_2),
    "3": ("Практика 3. Фибоначчи", practice_3),
    "4": ("Групповое задание 4. Вариант 5: чётные числа", practice_4),
    "5": ("СР 1. Инвентарь", independent_1),
    "6": ("СР 2. Пересечение текстов", independent_2),
    "7": ("СР 3. Разбиение на части", independent_3),
    "8": ("СР 4. Инверсия словаря (доп.)", independent_4),
    "9": ("СР 5. Анализ логов (доп.)", independent_5),
    "10": ("СР 6. Простые числа (доп.)", independent_6),
}


def run_task(choice: str, *, example: bool = False) -> None:
    title, task = TASKS[choice]
    print(f"\n{title}")
    if choice == "4" and example:
        practice_4(example=True)
    else:
        task()


def main() -> None:
    if len(sys.argv) > 1:
        choice = sys.argv[1]
        if choice == "all":
            for key in TASKS:
                run_task(key, example=True)
        elif choice in TASKS:
            run_task(choice)
        else:
            print("Введите номер от 1 до 10 или all.")
        return

    while True:
        print("\nМЕНЮ")
        for key, (title, _) in TASKS.items():
            print(f"{key}. {title}")
        print("11. Выполнить все задания с примерами")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()
        try:
            if choice == "0":
                print("Выход из программы")
                break
            if choice == "11":
                for key in TASKS:
                    run_task(key, example=True)
            elif choice in TASKS:
                run_task(choice)
            else:
                print("Неверный пункт меню")
        except (ValueError, OSError) as error:
            print("Ошибка:", error)


if __name__ == "__main__":
    main()
