numbers = [6]
is_sorted = True # сначала считаем список отсортированным
for i in range(len(numbers) - 1): # проверяем соседние числа
    if numbers[i] > numbers[i + 1]: # проверяем не нарушен ли порядок
        is_sorted = False # если есть нарушение то список не отсорт
        break # остановка проверки
if is_sorted:
    print("Отсортирован")
else:
    print("Не отсортирован")