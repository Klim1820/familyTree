bill = float(input("Сума рахунку: "))
percent = float(input("Відсоток чайових (%): "))

tip = bill * (percent / 100)
total = bill + tip

print("Чайові:",round(tip, 2 ))
print("Загальна сума:", round(total, 2))
