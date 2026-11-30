number = int(input("Enter a number : "))
for i in range(number):
    if i <= (number // 2):
        for j in range(i):
            print("*", end=" ")
    else:
        for j in range(number - i):
            print("*", end=" ")
    print()

import random

number = int(input("\nEntrer un nombre entre 0 et 100: "))
variable = random.randint(0,100)
while True :
    if number == variable:
        print("Exactement juste")
        break
    if number > variable:
        print("Le nombre est supérieure ")
        number = int(input("Entrer un nombre entre 0 et 100: "))
    if number < variable:
        print("Le nombre est inférieure ")
        number = int(input("Entrer un nombre entre 0 et 100: "))