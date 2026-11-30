dictionnaire = {
    "abc" : 7 ,
    "def" : 11 ,
    "ghi" : 13 ,
    "jkl" : 17 ,
    "mno" : 19 ,
}


print("\n(a) Imprimer la valeur dans le dictionnaire associé à la clé 'def' :" , dictionnaire['def'])
print("\n(b) Utilisez la méthode keys () pour afficher toutes les touches")
for kye in dictionnaire.keys():
    print(kye , end= " ")

print("\n\n(c) Faites une boucle sur le dictionnaire et imprimez toutes \n les clés et leurs valeurs associées")
for cle , value in dictionnaire.items():
    print(cle ," : " , value)

print("\n(d) Utilisez une instruction if pour vérifier si le dictionnaire contient la clé \n'pqr' et affichez une message indiquant si oui ou non.")


if "pqr" in dictionnaire.keys():
    print("Oui")
else:
    print("Non")

dictionnaire['abc'] = 123
print(dictionnaire)