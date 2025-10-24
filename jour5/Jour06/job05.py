# Job 05 - Manipulation de liste d'entiers

def remplacer_par_somme_voisins(L):
    """Fonction qui remplace L[3] par la somme de L[2] et L[4]"""
    L[3] = L[2] + L[4]
    return L

# Créer la liste
L = [10, 20, 30, 40, 50]

# Afficher la deuxième valeur (index 1)
print("Deuxième valeur:", L[1])

# Remplacer L[3] par la somme des voisins
L = remplacer_par_somme_voisins(L)
print("Liste après modification:", L)

# Afficher la dernière valeur
print("Dernière valeur:", L[-1])
