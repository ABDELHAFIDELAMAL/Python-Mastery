# Q 1
chaine1 = input("Entrer la chaine 1 :")
chaine2 = input("Entrer la chaine 2 :")

milieu = len(chaine1) // 2

resultat = chaine1[:milieu] + chaine2 + chaine1[milieu:]

print("Result = ", resultat)

# Q 2
chaine3 = input("Entrer la chaine avec la combinaison miniscule et majuscule :")
chaine31 = ''
chaine32 = ''
for i in chaine3 :
    if i.islower() :
        chaine31 += i
    if i.isupper() :
        chaine32 += i

print(chaine31 + chaine32)

# Q 3

chaine = input("Entrer une chaine : ")

if chaine == chaine[::-1] :
    print("la chaine est palindrome")
else :
    print("Non")

# Q 4
email = input("Entrez votre adresse e-mail : ")

username = email.split("@")[0]
domain = email.split("@")[1]

print("Nom d'utilisateur :", username)
print("Nom de domaine :", domain)

# Q 5
text = input("Entrez une chaîne : ")

ponctuation = ".,;:!?()[]{}'\"-"
resultat = ""

for char in text:
    if char not in ponctuation:
        resultat += char

print(resultat)

