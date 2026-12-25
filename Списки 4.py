numbers = [3, 8, 15, 22, 7, 10, 0, 41] # список чисел
even_numders = [] # пустой список создан
for number in numbers: # перебираем все числа по очереди
    if number % 2 == 0: # проверяем делится ли число на 2 без остатка
        even_numders.append(number) # append(number) добавляем подходящее число в новый список
print("Четные числа:", even_numders)
print("Количество чётных чисел:", len(even_numders)) # len(even_numders) считаем колво найденных чисел