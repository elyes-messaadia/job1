# Job 06 - Échanger la première et la dernière valeur

def echanger_premier_dernier(liste):
    """Fonction qui échange la première et la dernière valeur d'une liste"""
    if liste:  # Vérifier que la liste n'est pas vide
        liste[0], liste[-1] = liste[-1], liste[0]
    return liste

# Test
L = [1, 2, 3, 4, 5]
print("Liste originale:", L)
L = echanger_premier_dernier(L)
print("Liste après échange:", L)
