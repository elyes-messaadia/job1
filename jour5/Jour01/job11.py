# Job 11 - Vérifier si une chaîne contient le caractère 'e'

# Demande à l'utilisateur de saisir une chaîne
chaine = input("Entrez une chaîne de caractères : ")

# Vérifie si la chaîne contient 'e'
if 'e' in chaine or 'E' in chaine:
    print("La chaîne contient le caractère 'e'")
else:
    print("La chaîne ne contient pas le caractère 'e'")

# Alternative simple :
# if 'e' in chaine.lower():
#     print("La chaîne contient le caractère 'e'")
# else:
#     print("La chaîne ne contient pas le caractère 'e'")
