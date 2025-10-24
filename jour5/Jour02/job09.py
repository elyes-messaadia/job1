# Job 09 - Afficher les nombres pairs et impairs de 1 à 30

print("=== Nombres pairs ===")
for i in range(1, 31):
    if i % 2 == 0:
        print(i)

print("\n=== Nombres impairs ===")
for i in range(1, 31):
    if i % 2 != 0:
        print(i)
