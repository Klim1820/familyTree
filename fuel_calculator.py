
distance = float(input("Відстань (км): "))
consumption = float(input("Витрата на 100 км (л): "))
price = float(input("Ціна 1 літра: "))
liters = (distance / 100) * consumption
cost = liters * price 
people = int(input( "Люди: "))
per_person = cost/people

print("Витрата пального (л):",round(liters, 2 ))
print("Вартість поїздки:",round(cost, 2))
print ("Вартість поїздки з людини:",round(per_person,2))                               