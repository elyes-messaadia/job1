def afficher_signe(nombre):
    """Fonction qui affiche si un nombre est positif ou négatif"""
    if nombre > 0:
        print("positif")
    elif nombre < 0:
        print("négatif")
    else:
        print("zéro")


# Appels de la fonction avec différents paramètres
afficher_signe(10)
afficher_signe(-5)
afficher_signe(0)
afficher_signe(42)
afficher_signe(-100)
