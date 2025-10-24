# Job 05 - Afficher les nombres premiers jusqu'à 1000

def est_premier(n):
    """Fonction qui vérifie si un nombre est premier"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Vérifier les diviseurs impairs jusqu'à la racine carrée de n
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

# Afficher tous les nombres premiers jusqu'à 1000
print("Nombres premiers jusqu'à 1000 :")
for nombre in range(2, 1001):
    if est_premier(nombre):
        print(nombre, end=" ")
print()  # Retour à la ligne final
