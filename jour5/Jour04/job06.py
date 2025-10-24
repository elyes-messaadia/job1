# Job 06 - Fonction qui vérifie si un nombre est positif ou négatif

def verifier_signe(nombre):
    """Fonction qui affiche si un nombre est positif ou négatif"""
    if nombre > 0:
        print("positif")
    elif nombre < 0:
        print("négatif")
    else:
        print("zéro")

# Appels de la fonction avec différents paramètres
verifier_signe(10)
verifier_signe(-5)
verifier_signe(0)
verifier_signe(42)
verifier_signe(-100)
