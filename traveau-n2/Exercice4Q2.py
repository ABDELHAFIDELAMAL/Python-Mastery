
number = int(input("Entrer un nombre : "))

def factorial(number):
    if number == 1 or number == 0:
        return 1
    return number * factorial(number - 1)

print(f"factorial({number}) = {factorial(number)}")