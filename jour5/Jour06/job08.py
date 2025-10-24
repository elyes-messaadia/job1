# Job 08 - Somme des valeurs paires

L = [8, 24, 27, 48, 2, 16, 9, 7, 84, 91]

# Calculer la somme des valeurs paires
somme = 0
for nombre in L:
    if nombre % 2 == 0:
        somme += nombre

print(f"Somme des valeurs paires: {somme}")
