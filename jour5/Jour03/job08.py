# Job 08 - Déterminer le type de triangle

# Demander les trois longueurs à l'utilisateur
a = float(input("Entrez la longueur a : "))
b = float(input("Entrez la longueur b : "))
c = float(input("Entrez la longueur c : "))

# Vérifier si un triangle peut être construit (inégalité triangulaire)
if a + b > c and a + c > b and b + c > a:
    print("Un triangle peut être construit.")
    
    # Déterminer le type de triangle
    types = []
    
    # Vérifier si le triangle est équilatéral (tous les côtés égaux)
    if a == b == c:
        types.append("équilatéral")
    # Vérifier si le triangle est isocèle (au moins deux côtés égaux)
    elif a == b or a == c or b == c:
        types.append("isocèle")
    
    # Vérifier si le triangle est rectangle (théorème de Pythagore)
    # Trier les côtés pour avoir c comme hypoténuse potentielle
    cotes = sorted([a, b, c])
    if abs(cotes[0]**2 + cotes[1]**2 - cotes[2]**2) < 0.0001:  # Tolérance pour les flottants
        types.append("rectangle")
    
    # Afficher le type de triangle
    if types:
        print(f"Ce triangle est {' et '.join(types)}.")
    else:
        print("Ce triangle est quelconque.")
else:
    print("Impossible de construire un triangle avec ces longueurs.")
