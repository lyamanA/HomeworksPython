# See PyCharm help at https://www.jetbrains.com/help/pycharm/

# Задание 1
# В списке целых, заполненном случайными числами,
# определить минимальный,положительный элемент и максимальный, отрицательный элемент,
# посчитать количество отрицательных элементов, посчитать количество положительных элементов,
# посчитать количество нулей. Результаты вывести на экран.

import random

list_random = [random.randint(-20,20) for _ in range(20)]
# print(list_random)

min_positive_el = None
max_negative_el = None

count_positive = 0
count_negative = 0
count_zero = 0

for el in list_random:
    if el > 0:
        count_positive += 1
        if min_positive_el is None or el < min_positive_el:
            min_positive_el = el

    elif el < 0:
        count_negative += 1
        if max_negative_el is None or el > max_negative_el:
            max_negative_el = el
    else:
        count_zero += 1

# print("Минимальный положительный:",min_positive_el)
# print("Максимальный отрицательный:", max_negative_el)
# print("Количество положительных:", count_positive)
# print("Количество отрицательных:", count_negative)
# print("Количество нулей:", count_zero)


# Задание 2
# Пользователь с клавиатуры вводит список целых чисел и некоторое число.
# Необходимо удалить из списка все элементы, которые меньше заданного числа. Результат вывести на экран.

# input_list =  list(map(int, input("Enter the list of integer numbers: ").replace(",", " ").split()))
# input_raw = input("Enter the list of integer numbers: ")
#
# input_list = []
#
# for el in input_raw.replace(",", " ").split():
#     if el.lstrip("-").isdigit():
#         input_list.append(int(el))
#
#Если случайно попал символ в input list
import re

input_raw = input("Enter numbers: ")
numbers = re.findall(r'-?\d+', input_raw)
input_list = list(map(int, numbers))

print("Your list:",input_list)

input_some_number = int(input("Enter the number to be checked: "))
new_list = []
for el in input_list:
    if el >= input_some_number:
        new_list.append(el)


print("New list:",new_list)



