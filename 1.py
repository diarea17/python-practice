a = float(input("Введіть сторону a: "))
b = float(input("Введіть сторону b: "))
c = float(input("Введіть сторону c: "))

if a > 0 and b > 0 and c > 0:
    volume = a * b * c
    area = 2 * (a * b + b * c + a * c)
    print(f"Об'єм: {volume:.10g}, Площа поверхні: {area:.10g}")
else:
    print("Помилка: сторони мають бути більшими за 0")
