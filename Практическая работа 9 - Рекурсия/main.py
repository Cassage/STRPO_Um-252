import math

print("=== Практическая работа 9: Рекурсия в Python ===")

print("\n=== Вариант 6: Проверка на простоту (последняя цифра в зачетке) ===")

def is_prime(n, divisor=2):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % divisor == 0:
        return False
    if divisor * divisor > n:
        return True
    return is_prime(n, divisor + 1)

n6 = int(input("Введите число: "))
if is_prime(n6):
    print(f"Число {n6} простое")
else:
    print(f"Число {n6} составное")

print("\n=== Задача 2 из блока Б: Второе по величине число ===")

def find_second_max():
    """
    Рекурсивная функция для нахождения второго по величине числа в последовательности.
    Последовательность завершается числом 0.
    """
    num = int(input())
    
    if num == 0:
        # Базовый случай: конец последовательности
        return 0, 0  # возвращаем (максимум, второй максимум)
    
    # Рекурсивный вызов для остальной части последовательности
    max_val, second_max = find_second_max()
    
    if num > max_val:
        # Текущее число больше максимума
        return num, max_val
    elif num > second_max and num != max_val:
        # Текущее число больше второго максимума, но меньше максимума
        return max_val, num
    else:
        # Текущее число не влияет на максимумы
        return max_val, second_max

print("Введите последовательность натуральных чисел (завершите числом 0):")
max_val, second_max = find_second_max()

if second_max == 0:
    print("В последовательности недостаточно различных чисел для определения второго максимума")
else:
    print(f"Второе по величине число в последовательности: {second_max}")