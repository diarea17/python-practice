"""Самостійна робота № 12: сортування підрахунком (counting sort) за O(N + K)."""

import random


def counting_sort(arr):
    """Сортує масив невід'ємних цілих чисел у діапазоні 0..K за допомогою масиву частот.

    Часова складність: O(N + K), додаткова пам'ять: O(N + K),
    де N — довжина масиву, K — максимальний елемент.
    """
    for x in arr:
        if isinstance(x, bool) or not isinstance(x, int):
            raise ValueError("Усі елементи мають бути цілими числами")
        if x < 0:
            raise ValueError("Усі елементи мають бути невід'ємними")

    if not arr:
        return []

    k = max(arr)                       # верхня межа діапазону 0..K
    counts = [0] * (k + 1)             # масив частот

    for x in arr:                      # 1) рахуємо, скільки разів зустрівся кожен елемент
        counts[x] += 1

    result = []
    for value in range(k + 1):         # 2) виписуємо кожне значення стільки разів, скільки воно зустрілось
        result.extend([value] * counts[value])
    return result


def main():
    data = [4, 2, 2, 8, 3, 3, 1, 0, 4, 0]
    print("Вхідний масив:       ", data)
    print("Відсортований масив: ", counting_sort(data))

    # Автоматична перевірка на випадкових даних
    for _ in range(1000):
        size = random.randint(0, 50)
        sample = [random.randint(0, 100) for _ in range(size)]
        assert counting_sort(sample) == sorted(sample)
    print("Перевірка на 1000 випадкових масивах: OK")

    # Граничні випадки
    assert counting_sort([]) == []
    assert counting_sort([0]) == [0]
    assert counting_sort([5, 5, 5]) == [5, 5, 5]
    assert counting_sort([3, 2, 1, 0]) == [0, 1, 2, 3]
    print("Граничні випадки: OK")

    # Некоректні дані
    for bad in ([1, -2, 3], [1, 2.5], [True, 2]):
        try:
            counting_sort(bad)
        except ValueError as error:
            print(f"{bad} -> ValueError: {error}")


if __name__ == "__main__":
    main()
