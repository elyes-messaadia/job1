# Job 11 - Augmenter chaque élément de 1

L = [7, 11, 42, 39, 2]

print("Liste originale:", L)

# Augmenter chaque élément de 1
for i in range(0, 5):  # Sans utiliser len()
    L[i] = L[i] + 1

print("Liste après modification:", L)

# Alternative avec indice
# i = 0
# while i < 5:
#     L[i] += 1
#     i += 1
