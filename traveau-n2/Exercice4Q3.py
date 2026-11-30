def somme(n):
    if n == 0:
        return 0
    else:
        return n + somme(n - 1)


n = int(input("Entrez un nombre naturel : "))

print("La somme est :", somme(n))
