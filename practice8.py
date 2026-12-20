"""Практичне заняття № 8: Патерни роботи з масивами."""


def sliding_window_analysis(prices, k):
    """Задача 8.1. Аналіз коливань цін на акції за допомогою ковзного вікна розміру k.

    Для кожного вікна рахуємо середню ціну та розмах (max - min).
    Сума вікна оновлюється за O(1): додаємо новий елемент, віднімаємо той, що вийшов.
    """
    n = len(prices)
    if k <= 0 or k > n:
        raise ValueError("Розмір вікна має бути від 1 до len(prices)")

    window_sum = sum(prices[:k])          # перше вікно
    results = []                          # (початок, середнє, мін, макс, розмах)

    for start in range(n - k + 1):
        if start > 0:
            # Ковзання вікна: додаємо правий елемент, віднімаємо лівий
            window_sum += prices[start + k - 1] - prices[start - 1]
        window = prices[start:start + k]
        lo, hi = min(window), max(window)
        results.append((start, window_sum / k, lo, hi, hi - lo))

    return results


def build_prefix(values):
    """Префіксні суми: prefix[i] = values[0] + ... + values[i-1], prefix[0] = 0."""
    prefix = [0]
    for v in values:
        prefix.append(prefix[-1] + v)
    return prefix


def range_sum(prefix, left, right):
    """Сума values[left..right] включно за O(1): prefix[right+1] - prefix[left]."""
    return prefix[right + 1] - prefix[left]


def check_energy(consumption, queries, limit):
    """Задача 8.2. Перевірка енергоспоживання за інтервалами.

    Префіксні суми будуються один раз за O(n), кожен запит відповідає за O(1)
    (наївний спосіб: O(довжина інтервалу) на кожен запит).
    """
    prefix = build_prefix(consumption)
    report = []
    for left, right in queries:
        total = range_sum(prefix, left, right)
        report.append((left, right, total, total > limit))
    return report


if __name__ == "__main__":
    # ---------- Задача 8.1 ----------
    prices = [101, 103, 99, 105, 110, 108, 95, 97, 102, 107]
    k = 3
    print(f"Задача 8.1. Ціни: {prices}, вікно k = {k}")
    print(f"{'Вікно':>8} | {'Середнє':>8} | {'Мін':>5} | {'Макс':>5} | {'Розмах':>6}")
    analysis = sliding_window_analysis(prices, k)
    for start, avg, lo, hi, spread in analysis:
        print(f"{start:>3}..{start + k - 1:<3} | {avg:>8.2f} | {lo:>5} | {hi:>5} | {spread:>6}")
    worst = max(analysis, key=lambda r: r[4])
    print(f"Найбільша волатильність: вікно {worst[0]}..{worst[0] + k - 1}, розмах {worst[4]}")

    # ---------- Задача 8.2 ----------
    hours = [12, 15, 9, 20, 18, 7, 25, 30, 14, 11, 16, 22]   # кВт·год за кожну годину
    limit = 70
    queries = [(0, 3), (2, 6), (5, 8), (7, 11), (0, 11)]
    print(f"\nЗадача 8.2. Споживання: {hours}, ліміт = {limit} кВт·год")
    for left, right, total, over in check_energy(hours, queries, limit):
        status = "ПЕРЕВИЩЕННЯ" if over else "норма"
        print(f"Години {left:>2}..{right:<2}: {total:>4} кВт·год -> {status}")

    # Самоперевірка: префіксні суми дають той самий результат, що й наївна сума
    prefix = build_prefix(hours)
    for left, right in queries:
        assert range_sum(prefix, left, right) == sum(hours[left:right + 1])
    print("Самоперевірка пройдена: результати збігаються з наївним підрахунком")
