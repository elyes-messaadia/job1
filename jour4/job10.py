def verifier_parite(nombre):
    """
    Fonction qui vérifie si un nombre est pair ou impair
    Vérifie également si le nombre est un entier positif
    
    Args:
        nombre: Le nombre à vérifier
    """
    # Vérifier si c'est un nombre entier
    if not isinstance(nombre, int):
        print(f"{nombre} n'est pas un nombre entier")
        return
    
    # Vérifier si c'est un nombre positif
    if nombre < 0:
        print(f"{nombre} n'est pas un nombre positif")
        return
    
    # Vérifier la parité
    if nombre % 2 == 0:
        print(f"{nombre} est pair")
    else:
        print(f"{nombre} est impair")


# Appels de la fonction avec différentes valeurs
verifier_parite(10)
verifier_parite(7)
verifier_parite(0)
verifier_parite(42)
verifier_parite(15)
verifier_parite(-5)
verifier_parite(3.14)
