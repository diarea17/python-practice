"""Самостійна робота № 8: алгоритм Кадане (максимальна сума безперервного підмасиву)."""


def kadane(arr):
    """Повертає (максимальна сума, початковий індекс, кінцевий індекс).

    Інваріант: на початку кожної ітерації
      current_sum = найбільша сума підмасиву, що закінчується на попередньому елементі;
      best_sum    = найбільша сума серед усіх підмасивів у частині, яку вже пройшли.
    Складність: O(n) за часом, O(1) за додатковою пам'яттю.
    """
    if not arr:                                   # guard clause
        raise ValueError("Список не має бути порожнім")

    best_sum = current_sum = arr[0]
    best_start = best_end = current_start = 0

    for i in range(1, len(arr)):
        # Якщо накопичена сума від'ємна, вона лише зменшує результат: починаємо заново
        if current_sum < 0:
            current_sum = arr[i]
            current_start = i
        else:
            current_sum += arr[i]

        if current_sum > best_sum:                # знайшли кращий підмасив
            best_sum = current_sum
            best_start, best_end = current_start, i

    return best_sum, best_start, best_end


if __name__ == "__main__":
    # Ввід із самоперевірки завдання
    arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
    total, start, end = kadane(arr)
    print(f"arr = {arr}")
    print(f"Максимальна сума підмасиву {arr[start:end + 1]}: {total}")

    # Автотести
    assert kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == (6, 3, 6)
    assert kadane([5]) == (5, 0, 0)
    assert kadane([-3, -1, -2]) == (-1, 1, 1)       # усі від'ємні: беремо найбільший елемент
    assert kadane([1, 2, 3]) == (6, 0, 2)           # усі додатні: беремо весь масив
    try:
        kadane([])
    except ValueError:
        pass
    else:
        raise AssertionError("Для порожнього списку очікувалась помилка")
    print("Усі тести пройдено")
