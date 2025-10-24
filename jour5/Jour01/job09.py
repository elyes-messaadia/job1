# Job 09 - Gestion d'inventaire

# Création du produit
nom_produit = "Ordinateur portable"
prix_unitaire = 799.99
quantite_stock = 50

# Affichage des informations initiales
print("=== INFORMATIONS PRODUIT ===")
print(f"Nom: {nom_produit}")
print(f"Prix unitaire: {prix_unitaire}€")
print(f"Quantité en stock: {quantite_stock}")
print()

# Ajout de produits en stock
ajout = int(input("Combien de produits souhaitez-vous ajouter au stock ? "))
quantite_stock += ajout
print(f"Nouveau stock: {quantite_stock}")
print()

# Achat par un client
achat = int(input("Combien de produits souhaitez-vous acheter ? "))
if achat <= quantite_stock:
    quantite_stock -= achat
    print(f"Achat effectué. Stock restant: {quantite_stock}")
else:
    print("Stock insuffisant!")
print()

# Inflation de 10%
prix_unitaire = prix_unitaire * 1.10
print(f"Le prix a augmenté de 10% en raison de l'inflation.")
print()

# Affichage final
print("=== INFORMATIONS MISES À JOUR ===")
print(f"Nom: {nom_produit}")
print(f"Prix unitaire: {prix_unitaire:.2f}€")
print(f"Quantité en stock: {quantite_stock}")
