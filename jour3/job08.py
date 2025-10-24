# Job 08 - Classification de triangles

import math

def classify_triangle(a, b, c):
    """
    Détermine si trois longueurs forment un triangle et le classifie.
    
    Retourne un tuple (possible, types) où:
    - possible: bool indiquant si le triangle est constructible
    - types: liste des types (équilatéral, rectangle, isocèle, quelconque)
    """
    # Vérifier si le triangle est constructible (inégalité triangulaire)
    if a + b <= c or a + c <= b or b + c <= a:
        return False, []
    
    types = []
    
    # Vérifier si équilatéral
    if a == b == c:
        types.append("équilatéral")
    
    # Vérifier si rectangle (théorème de Pythagore)
    # Trier les côtés pour avoir la plus grande valeur en dernier
    sides = sorted([a, b, c])
    if math.isclose(sides[0]**2 + sides[1]**2, sides[2]**2, rel_tol=1e-9):
        types.append("rectangle")
    
    # Vérifier si isocèle (au moins deux côtés égaux)
    if (a == b or b == c or a == c) and "équilatéral" not in types:
        types.append("isocèle")
    
    # Si aucun type spécial, c'est quelconque
    if not types:
        types.append("quelconque")
    
    return True, types

if __name__ == "__main__":
    # Demander trois longueurs à l'utilisateur
    a = float(input("Entrez la longueur a: "))
    b = float(input("Entrez la longueur b: "))
    c = float(input("Entrez la longueur c: "))
    
    # Classifier le triangle
    possible, types = classify_triangle(a, b, c)
    
    if not possible:
        print("Il n'est pas possible de construire un triangle avec ces longueurs.")
    else:
        print(f"Il est possible de construire un triangle avec ces longueurs.")
        print(f"Type(s) de triangle: {', '.join(types)}")
