numbers = []

i = 1

while i <= 5:
    number = int(input("Enter a number: "))
    numbers.append(number)
    i += 1

op = input("Do you want to add more numbers? (Y/N): ").upper()

while op == "Y":
    number = int(input("Enter a number: "))
    numbers.append(number)

    op = input("Do you want to add another number? (Y/N): ").upper()

print("le nombre total des éléments de la liste :", len(numbers))
print("Le 4em element dans la list :" , numbers[3])
print("les trois derniers éléments de la liste:" , numbers[-1:-4:-1])
print("tous les éléments de la liste à l'exception des deux premiers:" , numbers[2:])
print("la liste dans l'ordre inverse:" , numbers[::-1])
print("Maximum =", max(numbers))
print("Minimum =", min(numbers))
print("Somme =" , sum(numbers))
print("Moyenne =", sum(numbers) / len(numbers))

if 0 in numbers:
    for i in numbers:
        if i == 0 :
            print( "l'index du premier zéro de la liste:", numbers.index(i))
            break
else:
    print("il n'y a pas de zéros.")

print("Numbers :" , numbers)
numbers.sort()
print("Apres Trie :" , numbers)
numbers.pop(0)
print(" Supprimez le premier élément de la liste et affichez la nouvelle liste." , numbers[0] , "\nNumbers :" , numbers )
numbers[-2] = 9876
print("Remplacez l'avant-dernier élément de la liste par 9876 et Affichez la nouvelle liste" , numbers)
numbers.append(-500)
print("Ajoutez la valeur -500 à la fin de la liste et Affichez la nouvelle liste." , numbers)