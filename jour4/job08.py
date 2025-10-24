def afficher_aliments(type, saison):
    """
    Fonction qui affiche des aliments selon le type et la saison
    
    Args:
        type: Type d'aliment ("fruits" ou "légume")
        saison: Saison ("hiver" ou "été")
    """
    if type == "fruits" and saison == "hiver":
        print("orange, mandarine et kiwi")
    elif type == "fruits" and saison == "été":
        print("Poire, fraise, cassis")
    elif type == "légume" and saison == "hiver":
        print("carotte, topinambour, endive")
    elif type == "légume" and saison == "été":
        print("artichaut, aubergine, navet")
    else:
        print("Combinaison non reconnue")


# Tests de la fonction
afficher_aliments("fruits", "hiver")
afficher_aliments("fruits", "été")
afficher_aliments("légume", "hiver")
afficher_aliments("légume", "été")
