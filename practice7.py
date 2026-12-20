"""Практичне заняття № 7: Керування потоком виконання."""


def multiplication_table(n):
    """Задача 7.1. Таблиця множення n x n з форматованим виведенням."""
    width = len(str(n * n)) + 1  # ширина стовпця за найбільшим добутком

    # Заголовок таблиці
    print(" " * width + " |" + "".join(f"{j:>{width}}" for j in range(1, n + 1)))
    print("-" * (width + 1) + "+" + "-" * (width * n))

    i = 1
    while i <= n:
        # Інваріант зовнішнього циклу: рядки 1..i-1 вже надруковані,
        # 1 <= i <= n + 1
        row = f"{i:>{width}} |"
        for j in range(1, n + 1):
            # Інваріант внутрішнього циклу: у row вже додано добутки i*1 .. i*(j-1)
            row += f"{i * j:>{width}}"
        print(row)
        i += 1
    # Після виходу: i == n + 1, усі n рядків надруковані


def fibonacci(n):
    """Задача 7.2. N-те число Фібоначчі циклом while (F(0)=0, F(1)=1)."""
    if n < 0:
        raise ValueError("N має бути невід'ємним")

    a, b = 0, 1  # a = F(0), b = F(1)
    k = 0
    while k < n:
        # Інваріант: a == F(k) і b == F(k+1), 0 <= k <= n
        a, b = b, a + b  # одночасне оновлення значень
        k += 1
    # Після виходу: k == n, тому a == F(n)
    return a


if __name__ == "__main__":
    print("Задача 7.1. Таблиця множення")
    size = int(input("Введіть розмір таблиці N: "))
    multiplication_table(size)

    print("\nЗадача 7.2. Число Фібоначчі")
    num = int(input("Введіть N: "))
    print(f"F({num}) = {fibonacci(num)}")
