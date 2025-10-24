# Job 09 - Maximum et minimum d'une liste

L = [8, 24, 27, 48, 2, 16, 9, 102, 7, 84, 91]

# Trouver le maximum
maximum = L[0]
for nombre in L:
    if nombre > maximum:
        maximum = nombre

# Trouver le minimum
minimum = L[0]
for nombre in L:
    if nombre < minimum:
        minimum = nombre

print(f"Maximum: {maximum}")
print(f"Minimum: {minimum}")
