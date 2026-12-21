"""Самостійна робота № 13: бінарний пошук — кількість входжень числа у відсортований масив за O(log N)."""

import bisect
import random


def lower_bound(arr, target):
    """Індекс першого елемента, який >= target (або len(arr), якщо такого немає)."""
    left, right = 0, len(arr)          # шукаємо в напіввідкритому проміжку [left, right)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1             # відповідь правіше за mid
        else:
            right = mid                # mid може бути відповіддю — залишаємо його
    return left


def upper_bound(arr, target):
    """Індекс першого елемента, який > target (або len(arr), якщо такого немає)."""
    left, right = 0, len(arr)
    while left < right:
        mid = (left + right) // 2
        if arr[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return left


def count_occurrences(arr, target):
    """Кількість входжень target у відсортований масив arr за O(log N)."""
    return upper_bound(arr, target) - lower_bound(arr, target)


def main():
    arr = [1, 2, 4, 4, 4, 5, 6, 8, 9]
    target = 4
    print(f"arr = {arr}, target = {target}")
    print(f"lower_bound = {lower_bound(arr, target)}, upper_bound = {upper_bound(arr, target)}")
    print(f"Кількість входжень: {count_occurrences(arr, target)}")

    # Граничні випадки
    assert count_occurrences([], 5) == 0
    assert count_occurrences([5], 5) == 1
    assert count_occurrences([5], 3) == 0
    assert count_occurrences([2, 2, 2, 2], 2) == 4
    assert count_occurrences([1, 2, 3], 0) == 0      # target менший за всі елементи
    assert count_occurrences([1, 2, 3], 10) == 0     # target більший за всі елементи
    assert count_occurrences([1, 3, 5], 4) == 0      # target всередині діапазону, але відсутній
    print("Граничні випадки: OK")

    # Порівняння з list.count та bisect на випадкових даних
    for _ in range(2000):
        size = random.randint(0, 60)
        sample = sorted(random.randint(0, 15) for _ in range(size))
        value = random.randint(-2, 17)
        assert count_occurrences(sample, value) == sample.count(value)
        assert lower_bound(sample, value) == bisect.bisect_left(sample, value)
        assert upper_bound(sample, value) == bisect.bisect_right(sample, value)
    print("Перевірка на 2000 випадкових масивах: OK")


if __name__ == "__main__":
    main()
