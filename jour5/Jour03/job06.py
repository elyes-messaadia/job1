# Job 06 - Vérifier si un nombre est pair ou impair

# Demander un nombre à l'utilisateur
nombre = int(input("Entrez un nombre : "))

# Vérifier si le nombre est pair
if nombre % 2 == 0:
    print(f"Le nombre {nombre} est pair")
else:
    print(f"Le nombre {nombre} est impair")
