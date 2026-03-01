number = input("Введите числа через пробел: ").split()
power = int(input("Введите степень: "))
result = []

for i in number:
    if not i.isalpha():
        i = float(i)
        result.append(i**power)
    else: result.append(i*power)

print(result)