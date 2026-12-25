numbers = [1, 2, 3, 4]
new_numbers = []
new_numbers.append(numbers[-1]) # numbers[-1] взяли последний элемент списка и append() добавили его в новый список
for i in range(len(numbers) - 1): # перебрали остальные элементы
    new_numbers.append(numbers[i]) # добавили их по порядку
    print("исходный список:", numbers)
    print("Новый список:", new_numbers)