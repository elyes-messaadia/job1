# Job 12 - Trier une liste sans fonction système (tri à bulles)

def trier_liste(liste):
    """Fonction qui trie une liste dans l'ordre croissant (tri à bulles)"""
    # Tri à bulles (Bubble Sort)
    n = 0
    # Compter le nombre d'éléments manuellement
    for element in liste:
        n += 1
    
    # Tri à bulles
    for i in range(n):
        for j in range(0, n - i - 1):
            if liste[j] > liste[j + 1]:
                # Échanger les éléments
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
    
    return liste

# Test
L = [64, 34, 25, 12, 22, 11, 90]
print("Liste originale:", L)
L_triee = trier_liste(L)
print("Liste triée:", L_triee)
