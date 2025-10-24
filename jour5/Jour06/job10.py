# Job 10 - Produit des valeurs dans l'intervalle [25, 90]

L = [8, 24, 27, 48, 2, 16, 9, 102, 7, 84, 91]

# Calculer le produit des valeurs dans [25, 90]
produit = 1
for nombre in L:
    if 25 <= nombre <= 90:
        produit *= nombre

print(f"Produit des valeurs dans [25, 90]: {produit}")
