import math

n = int(input("Кількість товарів: "))
prices = [float(input(f"Ціна товару {i + 1}: ")) for i in range(n)]
total = float(input("Сума в чеку: "))

calculated = math.fsum(prices)
print(f"Обчислена сума: {calculated:.2f}")

if math.isclose(calculated, total, rel_tol=0.0, abs_tol=0.005):
    print("Чек правильний")
else:
    print(f"Помилка в чеку, різниця: {total - calculated:.2f}")
