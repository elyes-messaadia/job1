# Job 08 - Fonction fruits et légumes de saison

def aliments_saison(type, saison):
    """Fonction qui affiche les fruits ou légumes selon la saison"""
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
aliments_saison("fruits", "hiver")
aliments_saison("fruits", "été")
aliments_saison("légume", "hiver")
aliments_saison("légume", "été")
