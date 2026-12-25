grades = [5, 4, 3, 5, 5, 4, 2] # список оценок
total = 0 # изначально сумма равно нулю
for grade in grades: # просматриваем каждую оценку по очереди
    total = total + grade # ПРИБАВЛЯЕМ КАЖДУЮ ОЦЕНКУ К СУММЕ
average = total / len(grades) # len (grades) это подсчет колва оценок
print("Сумма оценок:", total)
print("Средний балл:", round(average, 2)) # round(average, 2) это округление ср балл до двух знаков