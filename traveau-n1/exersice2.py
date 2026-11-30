from datetime import datetime
nom = input("Entrer votre nom : ")
age = int(input("Entrer votre age : "))
annee =  datetime.today().year - age
anne = annee + 100

print(f"votre nom est {nom}, est l'année où il aura 100 ans {anne}.")