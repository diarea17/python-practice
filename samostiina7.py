"""Самостійна робота № 7: сума простих чисел від 2 до N (вкладені цикли)."""

n = int(input("Введіть n: "))

total = 0
primes = []

for num in range(2, n + 1):          # зовнішній цикл: перебір кандидатів
    is_prime = True
    d = 2
    while d * d <= num:              # внутрішній цикл: пошук дільників до sqrt(num)
        if num % d == 0:
            is_prime = False
            break                    # знайшли дільник, далі перевіряти не потрібно
        d += 1
    if is_prime:
        total += num
        primes.append(num)

print(f"Сума простих чисел від 2 до {n} ({'+'.join(map(str, primes))}): {total}")
