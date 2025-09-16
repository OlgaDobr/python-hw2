# https://metanit.com/python/tutorial/3.1.php

# names = 'Alex Bob Sam'
# names += 'Nick'

# print(names)
# # names[0] = 'a'
# # ===========================================================
# list_names = ['Alex', 'Bob', 'Sam', 'Sam', 'Sam']
# print(list_names)
# list_names[0] = 'Anna'
# print(list_names)

# list_names += ['Nick']
# list_names.append('Max')

# list_names.pop(0)
# required_name = input('введите имя, которое хотите удалить: ')
# for name in list_names:
#     if name == required_name:
#         list_names.remove(name)

# print(list_names)

# list_nums = [i for i in range(1, 10, 2)]
# for i in range(0, 10, 2):
#     list_nums.append(i)

# print(list_nums)

list_names = ['Bob', 'Alex', 'Samuel', 'Sam']
list_names.sort()
print(list_names)

replaced_name = input('Какое имя вы хотите заменить?\n')
name = input('На какое имя вы хотите заменить?\n')
index = list_names.index(replaced_name)

list_names.insert(index, name)

print(list_names)

# len()
# [['Nick', 20]]

# Доработать программу. Добавить для каждого списка сортировку по возрасту.
adult = []
nonadult = []

#while len(adult) < 5 and len(nonadult) < 5:
  #  name = input('Input name: ')
  #  age = int(input('Input age: '))
  #  if age > 18:
    #    adult.append([name, age])
    #else:
    #    nonadult.append([name, age])

while len(adult) < 5 and len(nonadult) < 5:
    name = input('Input name: ')
    age = int(input('Input age: '))
    if age > 18:
        adult.append([name, age])
        adult.sort(key=lambda x: x[1])  # сортировка по возрасту
    else:
        nonadult.append([name, age])
        nonadult.sort(key=lambda x: x[1])  # сортировка по возрасту

print('Adult list:', adult)
print('Non-adult list:', nonadult)

