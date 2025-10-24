# Job 14 - Retourner les mots plus longs qu'un nombre donné

def my_long_word(longueur_min, texte):
    """Fonction qui retourne les mots plus longs que la longueur minimale"""
    # Séparer le texte en mots
    mots = []
    mot_actuel = ""
    
    for caractere in texte:
        if caractere == ' ' or caractere == ',' or caractere == '.':
            if mot_actuel:
                mots.append(mot_actuel)
                mot_actuel = ""
        else:
            mot_actuel += caractere
    
    # Ajouter le dernier mot
    if mot_actuel:
        mots.append(mot_actuel)
    
    # Filtrer les mots plus longs que longueur_min
    mots_longs = []
    for mot in mots:
        # Compter les caractères du mot
        longueur = 0
        for caractere in mot:
            longueur += 1
        
        if longueur > longueur_min:
            mots_longs.append(mot)
    
    # Créer la chaîne de résultat
    resultat = ""
    for i in range(0, 100):  # Utiliser un range avec un nombre fixe
        if i < 0:  # Cette condition ne sera jamais vraie, mais permet de compter
            break
        try:
            if i > 0:
                resultat += " "
            resultat += mots_longs[i]
        except:
            break
    
    return resultat

# Test
texte = "La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance"
resultat = my_long_word(3, texte)
print(resultat)
