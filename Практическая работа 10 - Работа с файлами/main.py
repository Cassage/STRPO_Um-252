import os

print("=== Практическая работа 10: Работа с файлами в Python ===")

print("\n=== Вариант 6: Работа с файлами для заданий из практической работы 8 (последняя цифра в зачетке) ===")

# Задание 1: Сумма элементов под главной диагональю
print("\n--- Задание 1: Сумма элементов под главной диагональю ---")

# Чтение матрицы из файла
input_file1 = "Практическая работа 10 - Работа с файлами/mavrinvv_um_252_vvod_1.txt"
output_file1 = "Практическая работа 10 - Работа с файлами/mavrinvv_um_252_vivod_1.txt"

try:
    with open(input_file1, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    # Преобразуем строки в матрицу
    matrix1 = []
    for line in lines:
        row = [int(x) for x in line.strip().split()]
        matrix1.append(row)
    
    print(f"Матрица из файла {input_file1}:")
    for row in matrix1:
        print(row)
    
    # Вычисляем сумму элементов под главной диагональю
    n = len(matrix1)
    sum_below_diagonal = 0
    for i in range(n):
        for j in range(i):
            sum_below_diagonal += matrix1[i][j]
    
    print(f"Сумма элементов под главной диагональю: {sum_below_diagonal}")
    
    # Записываем результат в файл
    with open(output_file1, 'w', encoding='utf-8') as file:
        file.write(f"Сумма элементов под главной диагональю: {sum_below_diagonal}")
    
    print(f"Результат записан в файл {output_file1}")

except FileNotFoundError:
    print(f"Файл {input_file1} не найден")
except Exception as e:
    print(f"Ошибка при обработке файла: {e}")

# Задание 2: Поиск наибольшего элемента на диагоналях и замена с центральным
print("\n--- Задание 2: Замена наибольшего элемента на диагоналях с центральным ---")

input_file2 = "Практическая работа 10 - Работа с файлами/mavrinvv_um_252_vvod_2.txt"
output_file2 = "Практическая работа 10 - Работа с файлами/mavrinvv_um_252_vivod_2.txt"

try:
    with open(input_file2, 'r', encoding='utf-8') as file:
        lines = file.readlines()
    
    # Преобразуем строки в матрицу
    matrix2 = []
    for line in lines:
        row = [int(x) for x in line.strip().split()]
        matrix2.append(row)
    
    print(f"Матрица из файла {input_file2}:")
    for row in matrix2:
        print(row)
    
    n = len(matrix2)
    if n % 2 == 0:
        print("Размер матрицы должен быть нечетным!")
    else:
        # Находим наибольший элемент на главной и побочной диагоналях
        max_element = matrix2[0][0]
        max_i, max_j = 0, 0
        
        for i in range(n):
            # Главная диагональ
            if matrix2[i][i] > max_element:
                max_element = matrix2[i][i]
                max_i, max_j = i, i
            
            # Побочная диагональ
            if matrix2[i][n-1-i] > max_element:
                max_element = matrix2[i][n-1-i]
                max_i, max_j = i, n-1-i
        
        # Центральный элемент
        center = n // 2
        center_element = matrix2[center][center]
        
        print(f"Наибольший элемент на диагоналях: {max_element} в позиции ({max_i}, {max_j})")
        print(f"Центральный элемент: {center_element}")
        
        # Меняем местами
        matrix2[max_i][max_j], matrix2[center][center] = matrix2[center][center], matrix2[max_i][max_j]
        
        print("Матрица после замены:")
        for row in matrix2:
            print(row)
        
        # Записываем результат в файл
        with open(output_file2, 'w', encoding='utf-8') as file:
            file.write(f"Наибольший элемент на диагоналях: {max_element}\n")
            file.write(f"Центральный элемент: {center_element}\n")
            file.write("Матрица после замены:\n")
            for row in matrix2:
                file.write(' '.join(map(str, row)) + '\n')
        
        print(f"Результат записан в файл {output_file2}")

except FileNotFoundError:
    print(f"Файл {input_file2} не найден")
except Exception as e:
    print(f"Ошибка при обработке файла: {e}")

print("\n=== Программа завершена ===")