first_list = input("Введите первый список: ").split()
second_list = input("Введите второй список: ").split()
set1 = set(first_list)
set2 = set(second_list)

print(f"Общие элементы: {set1.intersection(set2)}")