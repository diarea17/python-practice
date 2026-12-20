"""Практичне заняття № 9: Структура коду, функції та декомпозиція."""


# =====================================================================
# Задача 9.1. Декомпозиція системи аналізу студентських оцінок
# Кожна функція має одну відповідальність і є чистою (без побічних ефектів).
# =====================================================================

def validate_grades(grades):
    """Контракт: непорожній список цілих оцінок 0..100. Інакше ValueError."""
    if not grades:                                   # guard clause
        raise ValueError("Список оцінок порожній")
    for g in grades:
        if not isinstance(g, int) or not 0 <= g <= 100:
            raise ValueError(f"Некоректна оцінка: {g!r} (потрібно ціле 0..100)")


def average(grades):
    """Середнє арифметичне оцінок."""
    validate_grades(grades)
    return sum(grades) / len(grades)


def national_grade(score):
    """Переведення бала 0..100 у національну оцінку (раннє повернення)."""
    if score >= 90:
        return "відмінно"
    if score >= 74:
        return "добре"
    if score >= 60:
        return "задовільно"
    return "незадовільно"


def best_student(students):
    """Повертає (ім'я, середній бал) студента з найвищим середнім."""
    if not students:
        raise ValueError("Немає студентів")
    averages = {name: average(grades) for name, grades in students.items()}
    name = max(averages, key=averages.get)
    return name, averages[name]


def grade_distribution(students, step=10):
    """Розподіл середніх балів за діапазонами (параметр step за замовчуванням)."""
    distribution = {}
    for grades in students.values():
        low = int(average(grades) // step) * step
        label = f"{low}-{low + step - 1}"
        distribution[label] = distribution.get(label, 0) + 1
    return dict(sorted(distribution.items()))


def build_report(students):
    """Збирає текстовий звіт із результатів менших функцій."""
    lines = [f"{'Студент':<10} | {'Середній':>8} | Оцінка"]
    lines.append("-" * 36)
    for name, grades in students.items():
        avg = average(grades)
        lines.append(f"{name:<10} | {avg:>8.2f} | {national_grade(avg)}")
    top_name, top_avg = best_student(students)
    lines.append(f"Найкращий: {top_name} ({top_avg:.2f})")
    lines.append(f"Розподіл: {grade_distribution(students)}")
    return "\n".join(lines)


# =====================================================================
# Задача 9.2. Валідація та конвертація валют із контрактом
# =====================================================================

# Курси умовно до UAH: скільки гривень коштує 1 одиниця валюти (навчальні дані)
RATES = {"UAH": 1.0, "USD": 41.5, "EUR": 45.0, "PLN": 10.5}


def parse_amount(text):
    """Перетворює рядок на суму. Контракт: додатне число, кома або крапка."""
    if not isinstance(text, str):
        raise TypeError("Сума має бути рядком")
    try:
        amount = float(text.strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"Не вдалося розпізнати суму: {text!r}")
    if amount <= 0:
        raise ValueError("Сума має бути додатною")
    return amount


def convert(amount, from_cur, to_cur, rates=RATES, *, digits=2):
    """Конвертація валюти.

    Передумови (preconditions):
      * amount > 0;
      * from_cur і to_cur присутні в rates;
      * усі використані курси > 0.
    Постумова: результат >= 0, округлений до digits знаків.
    """
    if amount <= 0:
        raise ValueError("Сума має бути додатною")
    for cur in (from_cur, to_cur):
        if cur not in rates:
            raise ValueError(f"Невідома валюта: {cur}")
        if rates[cur] <= 0:
            raise ValueError(f"Некоректний курс для {cur}")
    if from_cur == to_cur:                    # раннє повернення
        return round(amount, digits)

    result = amount * rates[from_cur] / rates[to_cur]
    assert result >= 0, "Постумова порушена: від'ємний результат"
    return round(result, digits)


# =====================================================================
# Автотестування функцій за допомогою assert (підтема 9.10)
# =====================================================================

def run_tests():
    # --- 9.1 ---
    assert average([90, 80, 100]) == 90
    assert national_grade(95) == "відмінно"
    assert national_grade(74) == "добре"
    assert national_grade(60) == "задовільно"
    assert national_grade(59) == "незадовільно"
    students = {"Анна": [95, 90, 100], "Борис": [70, 65, 80], "Віка": [88, 92, 79]}
    assert best_student(students)[0] == "Анна"
    assert grade_distribution(students) == {"70-79": 1, "80-89": 1, "90-99": 1}

    # --- 9.2 ---
    assert convert(100, "USD", "UAH") == 4150.0
    assert convert(4150, "UAH", "USD") == 100.0
    assert convert(10, "EUR", "EUR") == 10.0
    assert parse_amount("12,5") == 12.5

    # Перевірка того, що контракт справді порушується на некоректних даних
    for bad_call in (
        lambda: average([]),
        lambda: average([101]),
        lambda: convert(-5, "USD", "UAH"),
        lambda: convert(5, "XXX", "UAH"),
        lambda: parse_amount("abc"),
    ):
        try:
            bad_call()
        except ValueError:
            pass
        else:
            raise AssertionError("Очікувалася помилка ValueError")

    print("Усі тести пройдено")


if __name__ == "__main__":
    students = {
        "Анна": [95, 90, 100, 92],
        "Борис": [70, 65, 80, 72],
        "Віка": [88, 92, 79, 85],
        "Гліб": [55, 60, 48, 62],
    }
    print("Задача 9.1. Аналіз оцінок")
    print(build_report(students))

    print("\nЗадача 9.2. Конвертація валют")
    for amount_text, src, dst in [("100", "USD", "UAH"), ("2500,50", "UAH", "EUR"), ("30", "PLN", "USD")]:
        value = parse_amount(amount_text)
        print(f"{value} {src} = {convert(value, src, dst)} {dst}")

    print("\nАвтотести")
    run_tests()
