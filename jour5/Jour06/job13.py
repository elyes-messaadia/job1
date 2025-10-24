# Job 13 - Supprimer les doublons sans fonction système

def supprimer_doublons(liste):
    """Fonction qui supprime les doublons d'une liste"""
    liste_unique = []
    
    for element in liste:
        # Vérifier si l'élément est déjà dans la liste unique
        est_present = False
        for elem in liste_unique:
            if elem == element:
                est_present = True
                break
        
        # Si pas présent, l'ajouter
        if not est_present:
            liste_unique.append(element)
    
    return liste_unique

# Test
L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
print("Liste originale:", L)
L_sans_doublons = supprimer_doublons(L)
print("Liste sans doublons:", L_sans_doublons)
