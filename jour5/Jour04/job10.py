# Job 10 - Fonction qui vérifie si un nombre est pair ou impair

def verifier_parite(nombre):
    """Fonction qui vérifie si un nombre est pair ou impair"""
    # Vérifier si le nombre est un entier
    if not isinstance(nombre, int):
        print("Erreur : Le nombre doit être un entier")
        return
    
    # Vérifier si le nombre est positif
    if nombre < 0:
        print("Erreur : Le nombre doit être positif")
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
verifier_parite(13)
verifier_parite(-5)      # Erreur : négatif
verifier_parite(3.5)     # Erreur : pas un entier
