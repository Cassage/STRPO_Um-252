import math

print("=== Практическая работа 7: Функции и процедуры в Python ===")

print("\n=== Вариант 6: НОД и НОК (последняя цифра в зачетке) ===")

print("\n--- Задание 1 ---")
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    return (a * b) // gcd(a, b)

a6 = int(input("Введите первое число: "))
b6 = int(input("Введите второе число: "))

nod6 = gcd(a6, b6)
nok6 = lcm(a6, b6)

print(f"НОД({a6}, {b6}) = {nod6}")
print(f"НОК({a6}, {b6}) = {nok6}")

print("\n--- Задание 2 ---")
def quadrilateral_area(a, b, c, d, diagonal):
    # Разбиваем четырехугольник на два треугольника по диагонали
    # Используем формулу Герона для каждого треугольника
    def triangle_area(x, y, z):
        s = (x + y + z) / 2
        return math.sqrt(s * (s - x) * (s - y) * (s - z))
    
    # Площадь первого треугольника (стороны a, b, diagonal)
    area1 = triangle_area(a, b, diagonal)
    # Площадь второго треугольника (стороны c, d, diagonal)
    area2 = triangle_area(c, d, diagonal)
    
    return area1 + area2

print("Вычисление площади выпуклого четырехугольника")
a_quad = float(input("Введите длину первой стороны: "))
b_quad = float(input("Введите длину второй стороны: "))
c_quad = float(input("Введите длину третьей стороны: "))
d_quad = float(input("Введите длину четвертой стороны: "))
diagonal_quad = float(input("Введите длину диагонали: "))

area_quad = quadrilateral_area(a_quad, b_quad, c_quad, d_quad, diagonal_quad)
print(f"Площадь четырехугольника: {area_quad:.2f}")