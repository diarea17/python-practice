"""Самостійна робота № 11: порівняння часу пошуку елемента в list (O(N)) та set (O(1))."""

import time

N = 500_000        # кількість елементів
TARGET = N - 1     # шуканий елемент (в кінці списку — найгірший випадок для list)
REPEATS = 10       # кількість повторів для усередненого результату


def measure(container, target):
    """Повертає (знайдено, час у секундах) однієї перевірки `target in container`."""
    start = time.perf_counter()
    found = target in container
    elapsed = time.perf_counter() - start
    return found, elapsed


def average_time(container, target, repeats):
    """Середній час перевірки наявності елемента за кілька запусків."""
    total = 0.0
    for _ in range(repeats):
        _, elapsed = measure(container, target)
        total += elapsed
    return total / repeats


def main():
    data_list = list(range(N))
    data_set = set(data_list)

    print(f"n = {N}, target = {TARGET}")

    found_list, t_list = measure(data_list, TARGET)
    found_set, t_set = measure(data_set, TARGET)
    print(f"List search: {t_list:.6f} сек (знайдено: {found_list})")
    print(f"Set search:  {t_set:.9f} сек (знайдено: {found_set})")

    avg_list = average_time(data_list, TARGET, REPEATS)
    avg_set = average_time(data_set, TARGET, REPEATS)
    print(f"\nСереднє за {REPEATS} запусків:")
    print(f"List search: {avg_list:.6f} сек")
    print(f"Set search:  {avg_set:.9f} сек")

    if avg_set > 0:
        print(f"\nSet швидший за list приблизно у {avg_list / avg_set:,.0f} разів")


if __name__ == "__main__":
    main()
