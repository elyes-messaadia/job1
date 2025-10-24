# Job 15 - Arrondir et trier une liste sans fonction système

def arrondir_nombre(nombre):
    """Fonction qui arrondit un nombre sans utiliser round()"""
    partie_entiere = int(nombre)
    partie_decimale = nombre - partie_entiere
    
    if partie_decimale >= 0.5:
        return partie_entiere + 1
    else:
        return partie_entiere

def trier_liste(liste):
    """Fonction qui trie une liste (tri à bulles)"""
    # Compter les éléments
    n = 0
    for element in liste:
        n += 1
    
    # Tri à bulles
    for i in range(n):
        for j in range(0, n - i - 1):
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
    
    return liste

# Liste de départ
L = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]

print("Liste originale:", L)

# Arrondir tous les nombres
liste_arrondie = []
for nombre in L:
    liste_arrondie.append(arrondir_nombre(nombre))

print("Liste arrondie:", liste_arrondie)

# Trier la liste
liste_triee = trier_liste(liste_arrondie)
print("Liste triée:", liste_triee)
