# Job 09 - Fonction calcul de moyenne et appréciation

def moyenne(note1, note2, note3):
    """Fonction qui retourne la moyenne de trois notes"""
    return (note1 + note2 + note3) / 3

# Demander les trois notes à l'utilisateur
note1 = float(input("Entrez la première note : "))
note2 = float(input("Entrez la deuxième note : "))
note3 = float(input("Entrez la troisième note : "))

# Calculer la moyenne
moyenne_etudiant = moyenne(note1, note2, note3)

# Afficher la moyenne
print(f"Moyenne de l'étudiant : {moyenne_etudiant:.2f}")

# Afficher l'appréciation selon la moyenne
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
