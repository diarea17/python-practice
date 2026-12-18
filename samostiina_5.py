numbers = [12, 45, 2, 89, 34, 6, 90, 23]

minimum = numbers[0]
maximum = numbers[0]

for x in numbers:
    if x < minimum:
        minimum = x
    if x > maximum:
        maximum = x

difference = maximum - minimum
print(f"Мінімум: {minimum}, Максимум: {maximum}, Різниця: {difference}")
