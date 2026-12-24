# Генератор четных чисел (задание в группе)

def chet_num(start, end):
    """Генерирует все четные числа из заданного диапазона."""
    for i in range(start, end + 1):
        if i % 2 == 0:
            yield i

# запрос ввода и валидация введенного значения
while True:
    try: 
        start_range = int(input("Введите начало диапазона:"))
        end_range = int(input("Введите конец диапазона:"))
        if start_range < end_range:
            break
        else:
            print("Ошибка! Начало должно быть меньше, чем конец")
    except ValueError:
        print("Ошибка! Вы ввели не целое число. Попробуйте снова")

# вывод результата
print(f"Четные числа в диапазоне от {start_range} до {end_range}:")
for num in chet_num(start_range, end_range):
    print(num, end=" ")
print()