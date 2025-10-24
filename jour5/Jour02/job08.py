# Job 08 - Boucle qui effectue 12 tours affichant le résultat du tour précédent + 2

# Résultat attendu : 0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22

resultat = 0
for i in range(12):  # 12 tours
    print(resultat)
    resultat += 2
