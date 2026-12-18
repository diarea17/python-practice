text = input("Введіть слово з малих латинських літер: ")
shift = int(input("Введіть зсув: "))

result = ""
for ch in text:
    position = ord(ch) - ord('a')
    new_position = (position + shift) % 26
    result += chr(new_position + ord('a'))

print(f'Зашифрований текст: "{result}"')
