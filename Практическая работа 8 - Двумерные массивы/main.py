import random

print("=== Практическая работа 8: Двумерные массивы в Python ===")

print("\n=== Вариант 6: Сумма элементов под главной диагональю (последняя цифра в зачетке) ===")

print("\n--- Задание 1 ---")
m6 = int(input("Введите размер квадратной матрицы: "))

A6 = [[random.randint(-10, 10) for _ in range(m6)] for _ in range(m6)]

print("Массив A:")
for row in A6:
    print(row)

sum_below_diagonal6 = 0
for i in range(m6):
    for j in range(i):
        sum_below_diagonal6 += A6[i][j]

print(f"Сумма элементов под главной диагональю: {sum_below_diagonal6}")

print("\n--- Задание 2 ---")
n6_2 = int(input("Введите размер квадратной матрицы (нечетное число): "))
if n6_2 % 2 == 0:
    print("Размер должен быть нечетным!")
else:
    A6_2 = [[random.uniform(-10, 10) for _ in range(n6_2)] for _ in range(n6_2)]
    
    print("Массив A:")
    for row in A6_2:
        print([f"{x:.2f}" for x in row])
    
    # Находим наибольший элемент на главной и побочной диагоналях
    max_element = A6_2[0][0]
    max_i, max_j = 0, 0
    
    for i in range(n6_2):
        # Главная диагональ
        if A6_2[i][i] > max_element:
            max_element = A6_2[i][i]
            max_i, max_j = i, i
        
        # Побочная диагональ
        if A6_2[i][n6_2-1-i] > max_element:
            max_element = A6_2[i][n6_2-1-i]
            max_i, max_j = i, n6_2-1-i
    
    # Центральный элемент (пересечение диагоналей)
    center = n6_2 // 2
    
    print(f"Наибольший элемент на диагоналях: {max_element:.2f} в позиции ({max_i}, {max_j})")
    print(f"Центральный элемент: {A6_2[center][center]:.2f}")
    
    # Меняем местами
    A6_2[max_i][max_j], A6_2[center][center] = A6_2[center][center], A6_2[max_i][max_j]
    
    print("Массив после замены:")
    for row in A6_2:
        print([f"{x:.2f}" for x in row])