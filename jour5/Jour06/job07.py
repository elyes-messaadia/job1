# Job 07 - Compter les multiples de 3

L = [8, 24, 48, 2, 16]

# Compter les multiples de 3
compteur = 0
for nombre in L:
    if nombre % 3 == 0:
        compteur += 1

print(f"Nombre de multiples de 3: {compteur}")
