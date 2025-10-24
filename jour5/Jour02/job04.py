# Job 04 - Tables de multiplication de 1 à N

# Demander à l'utilisateur de saisir N
N = int(input("Entrez un nombre entier supérieur à 0 : "))

# Vérifier que N est bien supérieur à 0
if N > 0:
    # Parcourir les tables de 1 à N
    for i in range(1, N + 1):
        print(f"\n=== Table de multiplication de {i} ===")
        for j in range(1, 11):  # Afficher jusqu'à 10
            resultat = i * j
            print(f"{i} x {j} = {resultat}")
else:
    print("Veuillez entrer un nombre supérieur à 0")
