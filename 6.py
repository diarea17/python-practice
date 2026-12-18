# Задача 6.1. Посимвольний аналіз рядка за ASCII без методів .is*()
print("Задача 6.1")
text = input("Введіть рядок: ")

digits = 0
upper = 0
lower = 0
other = 0

for ch in text:
    code = ord(ch)
    if 48 <= code <= 57:
        digits += 1
    elif 65 <= code <= 90:
        upper += 1
    elif 97 <= code <= 122:
        lower += 1
    else:
        other += 1

print(f"Цифр: {digits}, великих літер: {upper}, малих літер: {lower}, інших символів: {other}")

# Задача 6.2. Перевірка паліндрома без урахування регістру через ASCII
print()
print("Задача 6.2")
word = input("Введіть рядок для перевірки на паліндром: ")

cleaned = ""
for ch in word:
    code = ord(ch)
    if 65 <= code <= 90 or 1040 <= code <= 1071:
        cleaned += chr(code + 32)        # велика літера -> мала
    elif ch != " ":
        cleaned += ch

is_palindrome = True
for i in range(len(cleaned) // 2):
    if cleaned[i] != cleaned[len(cleaned) - 1 - i]:
        is_palindrome = False

print(f"Паліндром: {is_palindrome}")
