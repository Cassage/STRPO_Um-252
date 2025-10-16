print("=== Практическая работа 4: Циклы в Python ===")

print("\n=== Задание 1: Числа от A до B ===")
a1 = int(input("Введите A: "))
b1 = int(input("Введите B: "))

print(f"Числа от {a1} до {b1}:")
for i in range(a1, b1 + 1):
    print(i, end=" ")
print()

print("\n=== Задание 2: Числа в порядке возрастания/убывания ===")
a2 = int(input("Введите A: "))
b2 = int(input("Введите B: "))

if a2 < b2:
    print(f"Числа от {a2} до {b2} в порядке возрастания:")
    for i in range(a2, b2 + 1):
        print(i, end=" ")
else:
    print(f"Числа от {a2} до {b2} в порядке убывания:")
    for i in range(a2, b2 - 1, -1):
        print(i, end=" ")
print()

print("\n=== Задание 3: Нечетные числа в порядке убывания ===")
a3 = int(input("Введите A: "))
b3 = int(input("Введите B: "))

print(f"Нечетные числа от {a3} до {b3} в порядке убывания:")
for i in range(a3, b3 - 1, -1):
    if i % 2 != 0:
        print(i, end=" ")
print()

print("\n=== Задание 4: Сумма N чисел ===")
n4 = int(input("Введите количество чисел: "))

total4 = 0
for i in range(n4):
    num = int(input(f"Введите число {i+1}: "))
    total4 += num

print(f"Сумма {n4} чисел: {total4}")

print("\n=== Задание 5: Сумма кубов ===")
n5 = int(input("Введите n: "))

total5 = 0
for i in range(1, n5 + 1):
    total5 += i ** 3

print(f"Сумма 1³ + 2³ + ... + {n5}³ = {total5}")

print("\n=== Задание 6: Факториал ===")
n6 = int(input("Введите n: "))

factorial6 = 1
for i in range(1, n6 + 1):
    factorial6 *= i

print(f"{n6}! = {factorial6}")

print("\n=== Задание 7: Сумма факториалов ===")
n7 = int(input("Введите n: "))

total7 = 0
factorial7 = 1

for i in range(1, n7 + 1):
    factorial7 *= i
    total7 += factorial7

print(f"Сумма 1! + 2! + ... + {n7}! = {total7}")

print("\n=== Задание 8: Лесенка ===")
n8 = int(input("Введите n (≤ 9): "))

if n8 > 9:
    print("n должно быть ≤ 9")
else:
    print("Лесенка:")
    for i in range(1, n8 + 1):
        for j in range(1, i + 1):
            print(j, end="")
        print()

print("\n=== Задание 9: Сумма чисел Фибоначчи ===")
n9 = int(input("Введите количество чисел Фибоначчи: "))

if n9 <= 0:
    print("Количество должно быть положительным")
elif n9 == 1:
    total9 = 1
elif n9 == 2:
    total9 = 2
else:
    a, b = 1, 1
    total9 = 2
    for i in range(3, n9 + 1):
        c = a + b
        total9 += c
        a, b = b, c

if n9 > 0:
    print(f"Сумма первых {n9} чисел Фибоначчи: {total9}")

print("\n=== Задание 10: Сумма чисел Фибоначчи с K-го по N-е ===")
n10 = int(input("Введите N (количество чисел): "))
k10 = int(input("Введите K (начальный номер): "))

if k10 > n10 or k10 <= 0 or n10 <= 0:
    print("Неверные параметры")
else:
    fib = [1, 1]
    for i in range(2, n10):
        fib.append(fib[i-1] + fib[i-2])
    
    total10 = sum(fib[k10-1:n10])
    
    print(f"Числа Фибоначчи: {fib}")
    print(f"Сумма с {k10}-го по {n10}-е число: {total10}")
