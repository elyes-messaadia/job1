# Job 03 - Afficher tous les nombres de 0 à 100 SAUF 26, 37, 88

for i in range(101):  # De 0 à 100 inclus
    if i != 26 and i != 37 and i != 88:
        print(i)

# Alternative avec 'not in' :
# for i in range(101):
#     if i not in [26, 37, 88]:
#         print(i)
