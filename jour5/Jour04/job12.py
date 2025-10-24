# Job 12 - Fonction qui inverse une chaîne de caractères

def inverser_chaine(chaine):
    """Fonction qui retourne une chaîne inversée"""
    return chaine[::-1]

# Tests de la fonction
print(inverser_chaine("nikana"))           # anakin
print(inverser_chaine("hello"))            # olleh
print(inverser_chaine("Python"))           # nohtyP
print(inverser_chaine("La Plateforme"))    # emroftalP aL

# Version interactive
texte = input("Entrez un texte à inverser : ")
resultat = inverser_chaine(texte)
print(f"Texte inversé : {resultat}")
