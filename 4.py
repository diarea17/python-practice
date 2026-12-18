# Задача 4.1. Ролі та права доступу через бітові маски
READ = 1 << 0      # 0001
WRITE = 1 << 1     # 0010
DELETE = 1 << 2    # 0100
ADMIN = 1 << 3     # 1000

permissions = 0
print("Задача 4.1")
print(f"Початкові права: {permissions:04b}")

permissions |= READ | WRITE
print(f"Видано READ і WRITE: {permissions:04b}")

print(f"Є право WRITE: {bool(permissions & WRITE)}")
print(f"Є право DELETE: {bool(permissions & DELETE)}")

permissions &= ~WRITE
print(f"Забрано WRITE: {permissions:04b}")

permissions ^= ADMIN
print(f"Перемкнено ADMIN: {permissions:04b}")

permissions ^= ADMIN
print(f"Перемкнено ADMIN ще раз: {permissions:04b}")

# Задача 4.2. Бітовий аналіз цілого числа без розгалужень та циклів
print()
print("Задача 4.2")
n = int(input("Введіть невід'ємне ціле число: "))

print(f"Двійковий запис: {bin(n)}")
print(f"Число парне: {not n & 1}")
print(f"Степінь двійки: {n > 0 and n & (n - 1) == 0}")
print(f"Кількість встановлених бітів: {bin(n).count('1')}")
print(f"Молодший встановлений біт: {n & -n}")
print(f"Число без молодшого біта: {n & (n - 1)}")
print(f"Старші біти після зсуву вправо на 2: {n >> 2}")
print(f"Число, помножене на 8 зсувом: {n << 3}")
