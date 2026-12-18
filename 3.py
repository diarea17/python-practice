import math

a = float(input("Введіть катет a: "))
b = float(input("Введіть катет b: "))
expected_c = float(input("Введіть очікуване значення c: "))

if a > 0 and b > 0:
    c = math.sqrt(a ** 2 + b ** 2)
    perimeter = a + b + c
    matches = math.isclose(c, expected_c, abs_tol=1e-6)
    print(f"Гіпотенуза: {c}, Периметр: {perimeter}, Збігається: {matches}")
else:
    print("Помилка: катети мають бути більшими за 0")
