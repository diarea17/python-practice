"""Самостійна робота № 9: чиста функція calculate_discount з контрактом та автотестами."""


def calculate_discount(price, discount_percent):
    """Повертає підсумкову ціну зі знижкою, округлену до 2 знаків.

    Чиста функція: результат залежить лише від аргументів, побічних ефектів немає.

    Передумови (контракт):
      * price — число (не bool), price >= 0;
      * discount_percent — число (не bool), 0 <= discount_percent <= 100.
    Інакше генерується ValueError.
    Постумова: 0 <= результат <= price.
    """
    # Guard clauses: перевірка типів і діапазонів
    for name, value in (("price", price), ("discount_percent", discount_percent)):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} має бути числом, отримано {value!r}")
    if price < 0:
        raise ValueError("Ціна не може бути від'ємною")
    if not 0 <= discount_percent <= 100:
        raise ValueError("Відсоток знижки має бути в межах 0..100")

    result = round(price - price * discount_percent / 100, 2)
    assert 0 <= result <= price, "Постумова порушена"
    return result


def expect_value_error(*args):
    """Допоміжна функція для тестів: перевіряє, що виклик кидає ValueError."""
    try:
        calculate_discount(*args)
    except ValueError:
        return
    raise AssertionError(f"Для аргументів {args} очікувалась помилка ValueError")


def run_tests():
    # Коректні дані
    assert calculate_discount(200.0, 15.0) == 170.0      # приклад із завдання
    assert calculate_discount(100, 0) == 100             # без знижки
    assert calculate_discount(100, 100) == 0             # повна знижка
    assert calculate_discount(0, 50) == 0                # нульова ціна
    assert calculate_discount(99.99, 10) == 89.99        # округлення до 2 знаків

    # Чистота функції: повторний виклик дає той самий результат
    assert calculate_discount(250, 20) == calculate_discount(250, 20) == 200.0

    # Некоректні дані
    expect_value_error(-1, 10)          # від'ємна ціна
    expect_value_error(100, -5)         # відсоток менше 0
    expect_value_error(100, 100.1)      # відсоток більше 100
    expect_value_error("100", 10)       # ціна не число
    expect_value_error(100, None)       # відсоток не число
    expect_value_error(True, 10)        # bool не вважається числом

    print("Усі тести пройдено")


if __name__ == "__main__":
    print(calculate_discount(200.0, 15.0))
    run_tests()
