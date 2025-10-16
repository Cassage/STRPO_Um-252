print("=== Практическая работа 3: Структура ветвления в Python ===")

print("\n=== Задание 1.1: Числа в интервале [1,3] ===")
a1_1 = int(input("Введите первое целое число: "))
b1_1 = int(input("Введите второе целое число: "))
c1_1 = int(input("Введите третье целое число: "))

numbers_in_range = []
if 1 <= a1_1 <= 3:
    numbers_in_range.append(a1_1)
if 1 <= b1_1 <= 3:
    numbers_in_range.append(b1_1)
if 1 <= c1_1 <= 3:
    numbers_in_range.append(c1_1)

if numbers_in_range:
    print(f"Числа, принадлежащие интервалу [1,3]: {numbers_in_range}")
else:
    print("Ни одно из чисел не принадлежит интервалу [1,3]")

print("\n=== Задание 1.2: Двузначное число с одинаковыми цифрами ===")
num1_2 = int(input("Введите двузначное число: "))

if 10 <= num1_2 <= 99:
    first_digit = num1_2 // 10
    second_digit = num1_2 % 10
    
    if first_digit == second_digit:
        print("Да")
    else:
        print("Нет")
else:
    print("Ошибка: введите двузначное число")

print("\n=== Задание 2: Вариант 6 ===")
a2 = float(input("Введите число a: "))
b2 = float(input("Введите число b: "))

if a2 < b2 and b2 > 4:
    x = a2 + b2
    print(f"Условие: a < b и b > 4, x = a + b = {x}")
elif a2 > b2:
    x = a2 - b2
    print(f"Условие: a > b, x = a - b = {x}")
else:
    x = a2 ** 2
    print(f"Остальные случаи, x = a^2 = {x}")

print(f"Результат: x = {x}")

print("\n=== Задание 3: Вариант 6 - Проверка на кратность 7 ===")
num3 = int(input("Введите число: "))

if num3 % 7 == 0:
    print(f"Число {num3} кратно 7")
else:
    print(f"Число {num3} не кратно 7")