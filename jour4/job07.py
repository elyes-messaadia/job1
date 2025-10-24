def identifier_developpeur(langage):
    """Fonction qui identifie le type de développeur selon le langage"""
    if langage == "JavaScript":
        print("tu es un développeur web")
    elif langage == "python":
        print("tu es un développeur IA")
    elif langage == "java":
        print("tu es un développeur logiciel")
    elif langage == "reactjs":
        print("tu es un développeur mobile")
    else:
        print("un jour, je serai le meilleur développeur...")


# Tests de la fonction
identifier_developpeur("JavaScript")
identifier_developpeur("python")
identifier_developpeur("java")
identifier_developpeur("reactjs")
identifier_developpeur("C++")
