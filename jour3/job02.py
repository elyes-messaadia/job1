# Job 02 - Vérification du droit de vote

def can_vote(age):
    """Vérifie si une personne peut voter selon son âge."""
    if age >= 18:
        return "Tu peux voter"
    else:
        return "Tu ne peux pas voter"

if __name__ == "__main__":
    # Initialiser une variable contenant l'âge
    age = 20  # Vous pouvez modifier cette valeur pour tester
    
    # Afficher le message approprié
    print(can_vote(age))
