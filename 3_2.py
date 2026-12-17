import math

a = float(input("Сторона a: "))
b = float(input("Сторона b: "))
c = float(input("Сторона c: "))

if min(a, b, c) <= 0:
    print("Помилка: сторони мають бути додатними")
else:
    p = (a + b + c) / 2
    radicand = p * (p - a) * (p - b) * (p - c)
    eps = 1e-12 * p ** 4

    if radicand < -eps:
        print("Помилка: такого трикутника не існує")
    else:
        area = math.sqrt(max(radicand, 0.0))
        print(f"Площа трикутника: {area:.4f}")
