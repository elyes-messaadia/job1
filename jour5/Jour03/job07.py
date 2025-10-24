# Job 07 - Suite pyramidale avec l'alphabet

# Chaîne de base
chaine = "abcdefghijklmnopqrstuvwxyz" * 10

# Index pour parcourir la chaîne
index = 0

# Nombre de caractères à afficher sur chaque ligne
ligne = 1

# Continuer tant qu'il y a des caractères disponibles
while index < len(chaine):
    # Afficher 'ligne' caractères
    print(chaine[index:index + ligne])
    
    # Passer à la ligne suivante
    index += ligne
    ligne += 1
