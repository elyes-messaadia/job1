# Job 01 - Comparaison de deux valeurs

def compare_values(valeur1, valeur2):
    """Compare deux valeurs et retourne le message approprié."""
    if valeur1 == valeur2:
        return "Valeur1 est égal à valeur2"
    else:
        return "Les deux valeurs ne sont pas égales"

if __name__ == "__main__":
    # Demander deux valeurs à l'utilisateur
    valeur1 = input("Entrez la première valeur: ")
    valeur2 = input("Entrez la deuxième valeur: ")
    
    # Afficher le résultat de la comparaison
    print(compare_values(valeur1, valeur2))
