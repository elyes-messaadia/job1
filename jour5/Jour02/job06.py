# Job 06 - Multiplication de N par 7 avec une boucle while

# Demander à l'utilisateur de saisir N
N = int(input("Entrez un nombre entier : "))

# Utiliser une boucle while pour afficher les multiplications
i = 1
while i <= N:
    resultat = i * 7
    print(f"{i} x 7 = {resultat}")
    i += 1
