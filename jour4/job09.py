def moyenne(note1, note2, note3):
    """
    Fonction qui calcule la moyenne de trois notes
    
    Args:
        note1, note2, note3: Les trois notes
    
    Returns:
        La moyenne des trois notes
    """
    return (note1 + note2 + note3) / 3


# Demander à l'utilisateur de saisir trois notes
print("Veuillez saisir trois notes :")
note1 = float(input("Note 1 : "))
note2 = float(input("Note 2 : "))
note3 = float(input("Note 3 : "))

# Calculer la moyenne
moyenne_etudiant = moyenne(note1, note2, note3)

# Afficher la moyenne
print(f"Moyenne de l'étudiant : {moyenne_etudiant:.2f}")

# Afficher l'appréciation
if 15 <= moyenne_etudiant <= 20:
    print("Très bon élève")
elif 11 <= moyenne_etudiant <= 14:
    print("Bon élève")
elif 8 <= moyenne_etudiant <= 10:
    print("Élève moyen")
elif 0 <= moyenne_etudiant <= 7:
    print("Élève devant faire des efforts")
else:
    print("Moyenne invalide")
