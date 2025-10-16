import random

print("=== Практическая работа 6: Работа со списками в Python ===")

print("\n=== Вариант 6: Максимальный элемент и сравнение (последняя цифра в зачетке) ===")

print("\n--- Задание 1 ---")
arr6 = [random.randint(-10, 10) for _ in range(10)]

max_element6 = max(arr6)
count_less6 = 0
count_greater6 = 0

for element in arr6:
    if element < max_element6:
        count_less6 += 1
    elif element > max_element6:
        count_greater6 += 1

print(f"Массив: {arr6}")
print(f"Максимальный элемент: {max_element6}")
print(f"Количество меньших максимального: {count_less6}")
print(f"Количество больших максимального: {count_greater6}")

print("\n--- Задание 2 ---")
arr6_2 = [int(input(f"Введите элемент {i+1}: ")) for i in range(10)]

sum_greater_5 = 0
for element in arr6_2:
    if element > 5:
        sum_greater_5 += element

print(f"Массив: {arr6_2}")
print(f"Сумма чисел больше 5: {sum_greater_5}")