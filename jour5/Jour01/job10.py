# Job 10 - Simulation financière pour un investissement

# Initialisation
montant_initial = 10000
taux_rendement = 5  # en pourcentage

# Calcul et affichage du gain annuel initial
gain_annuel = montant_initial * (taux_rendement / 100)
print("=== INVESTISSEMENT INITIAL ===")
print(f"Montant initial: {montant_initial}€")
print(f"Taux de rendement: {taux_rendement}%")
print(f"Gain annuel: {gain_annuel}€")
print()

# L'investisseur augmente son capital de 5000€, le taux augmente de 2%
montant_initial += 5000
taux_rendement += 2

# Nouveau calcul
gain_annuel = montant_initial * (taux_rendement / 100)
print("=== APRÈS AUGMENTATION DU CAPITAL ===")
print(f"Nouveau montant: {montant_initial}€")
print(f"Nouveau taux: {taux_rendement}%")
print(f"Nouveau gain annuel: {gain_annuel}€")
print()

# L'investisseur retire 10% du montant total, le rendement diminue de 1%
retrait = montant_initial * 0.10
montant_initial -= retrait
taux_rendement -= 1

# Calcul final
gain_annuel = montant_initial * (taux_rendement / 100)
print("=== APRÈS RETRAIT DE 10% ===")
print(f"Montant retiré: {retrait}€")
print(f"Montant final: {montant_initial}€")
print(f"Taux final: {taux_rendement}%")
print(f"Gain annuel final: {gain_annuel}€")
