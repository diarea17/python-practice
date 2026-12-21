"""Самостійна робота № 10: рекурсивне обчислення цифрового кореня числа."""


def digit_sum(n):
    """Сума цифр невід'ємного цілого числа (рекурсивно)."""
    if n < 10:                          # базовий випадок: одна цифра
        return n
    return n % 10 + digit_sum(n // 10)  # остання цифра + сума цифр решти числа


def digital_root(n):
    """Цифровий корінь: сума цифр додається, поки результат не стане однозначним.

    Базовий випадок: n < 10 -> результат уже однозначний.
    Рекурсивний крок: digital_root(сума цифр n); число стає меншим,
    тому рекурсія гарантовано завершується.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise ValueError("Потрібне ціле число")
    if n < 0:
        raise ValueError("Число має бути невід'ємним")

    if n < 10:                          # базовий випадок
        return n
    return digital_root(digit_sum(n))   # рекурсивний крок


def digital_root_trace(n):
    """Повертає ланцюжок перетворень, наприклад '9875 -> 29 -> 11 -> 2'."""
    chain = [str(n)]
    while n >= 10:
        n = digit_sum(n)
        chain.append(str(n))
    return " -> ".join(chain)


def run_tests():
    assert digital_root(9875) == 2                  # приклад із завдання
    assert digital_root(0) == 0
    assert digital_root(7) == 7
    assert digital_root(10) == 1
    assert digital_root(99) == 9
    assert digital_root(123456789) == 9
    assert digital_root(10 ** 18) == 1              # дуже велике число

    # Перевірка математичною формулою: для n > 0 корінь = 1 + (n - 1) % 9
    for n in range(1, 2000):
        assert digital_root(n) == 1 + (n - 1) % 9

    for bad in (-5, 3.14, "123", None, True):
        try:
            digital_root(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"Для {bad!r} очікувалась помилка ValueError")

    print("Усі тести пройдено")


if __name__ == "__main__":
    number = 9875
    print(f"Ввід: number = {number}")
    print(f"Ланцюжок: {digital_root_trace(number)}")
    print(f"Цифровий корінь: {digital_root(number)}")
    run_tests()
