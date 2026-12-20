"""Практичне заняття № 10: Рекурсія та декомпозиція задач методом «Поділяй і володарюй»."""

import sys
from math import comb


# =====================================================================
# Задача 10.1. Рекурсивне піднесення до степеня за O(log N)
# =====================================================================

def fast_pow(base, exp):
    """Швидке піднесення base ** exp (exp — ціле число).

    Поділяй і володарюй: base^n = (base^(n/2))^2 для парного n,
    base^n = base * base^(n-1) для непарного n.
    Глибина рекурсії ~ log2(n), а не n.
    """
    if not isinstance(exp, int):
        raise ValueError("Степінь має бути цілим числом")
    if exp < 0:                                   # від'ємний степінь: 1 / base^(-exp)
        if base == 0:
            raise ValueError("0 не можна підносити до від'ємного степеня")
        return 1 / fast_pow(base, -exp)
    if exp == 0:                                  # базовий випадок
        return 1
    if exp % 2 == 0:                              # рекурсивний крок: розмір задачі вдвічі менший
        half = fast_pow(base, exp // 2)           # одне рекурсивне обчислення, а не два
        return half * half
    return base * fast_pow(base, exp - 1)


def fast_pow_calls(base, exp):
    """Повертає (результат, кількість рекурсивних викликів) для демонстрації O(log N)."""
    calls = 0

    def helper(n):
        nonlocal calls
        calls += 1
        if n == 0:
            return 1
        if n % 2 == 0:
            half = helper(n // 2)
            return half * half
        return base * helper(n - 1)

    return helper(exp), calls


# =====================================================================
# Задача 10.2. Генерація правильних дужкових послідовностей (Backtracking)
# =====================================================================

def generate_parentheses(n):
    """Усі правильні дужкові послідовності з n пар дужок.

    Backtracking: на кожному кроці пробуємо додати '(' або ')',
    відсікаючи гілки, які вже не можуть стати правильними.
      * '(' можна додати, якщо відкритих менше n;
      * ')' можна додати, якщо закритих менше, ніж відкритих.
    """
    if not isinstance(n, int) or n < 0:
        raise ValueError("n має бути невід'ємним цілим числом")

    result = []

    def backtrack(current, opened, closed):
        if len(current) == 2 * n:                 # базовий випадок: послідовність готова
            result.append("".join(current))
            return
        if opened < n:
            current.append("(")                   # зробити вибір
            backtrack(current, opened + 1, closed)
            current.pop()                         # відкотитися (backtrack)
        if closed < opened:
            current.append(")")
            backtrack(current, opened, closed + 1)
            current.pop()

    backtrack([], 0, 0)
    return result


# =====================================================================
# Додатково: мемоізація (10.9) та глибина рекурсії (10.5)
# =====================================================================

def fib_naive(n, counter):
    counter[0] += 1
    if n < 2:
        return n
    return fib_naive(n - 1, counter) + fib_naive(n - 2, counter)


def fib_memo(n, memo=None, counter=None):
    if memo is None:
        memo = {}
    if counter is not None:
        counter[0] += 1
    if n < 2:
        return n
    if n not in memo:                             # обчислюємо кожне значення лише раз
        memo[n] = fib_memo(n - 1, memo, counter) + fib_memo(n - 2, memo, counter)
    return memo[n]


def depth_demo(n):
    """Лінійна рекурсія глибини n: показує переповнення стеку."""
    return 0 if n == 0 else 1 + depth_demo(n - 1)


# =====================================================================
# Автотести
# =====================================================================

def run_tests():
    # 10.1
    for base, exp in [(2, 10), (3, 0), (5, 1), (7, 13), (2, 30), (-2, 5), (10, 6)]:
        assert fast_pow(base, exp) == base ** exp
    assert fast_pow(2, -3) == 0.125
    assert fast_pow(2.5, 2) == 6.25
    for bad in (lambda: fast_pow(2, 1.5), lambda: fast_pow(0, -1)):
        try:
            bad()
        except ValueError:
            pass
        else:
            raise AssertionError("Очікувалась помилка ValueError")

    # 10.2: кількість послідовностей дорівнює числу Каталана C(2n, n) / (n + 1)
    assert generate_parentheses(0) == [""]
    assert generate_parentheses(1) == ["()"]
    assert generate_parentheses(3) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
    for n in range(0, 9):
        seqs = generate_parentheses(n)
        assert len(seqs) == comb(2 * n, n) // (n + 1)
        assert len(set(seqs)) == len(seqs)        # без дублікатів

    # 10.9
    assert fib_memo(30) == fib_naive(30, [0]) == 832040

    print("Усі тести пройдено")


if __name__ == "__main__":
    print("Задача 10.1. Швидке піднесення до степеня")
    for base, exp in [(2, 10), (3, 13), (2, 30), (2, -3)]:
        print(f"{base}^{exp} = {fast_pow(base, exp)}")
    result, calls = fast_pow_calls(2, 1000)
    print(f"2^1000: {calls} рекурсивних викликів (наївно було б 1000)")

    print("\nЗадача 10.2. Правильні дужкові послідовності")
    for n in (1, 2, 3):
        seqs = generate_parentheses(n)
        print(f"n = {n}: {len(seqs)} шт. -> {seqs}")
    print(f"n = 8: {len(generate_parentheses(8))} послідовностей (число Каталана C8 = 1430)")

    print("\nМемоізація: Fibonacci(25)")
    c_naive, c_memo = [0], [0]
    fib_naive(25, c_naive)
    fib_memo(25, counter=c_memo)
    print(f"Без мемоізації: {c_naive[0]} викликів, з мемоізацією: {c_memo[0]} викликів")

    print("\nГлибина рекурсії")
    limit = sys.getrecursionlimit()
    print(f"Ліміт рекурсії Python: {limit}")
    try:
        depth_demo(limit * 2)
    except RecursionError:
        print("RecursionError: стек викликів переповнено")

    print("\nАвтотести")
    run_tests()
