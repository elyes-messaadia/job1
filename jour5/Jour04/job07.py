# Job 07 - Fonction qui identifie le type de développeur

def type_developpeur(langage):
    """Fonction qui affiche le type de développeur selon le langage"""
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
type_developpeur("JavaScript")
type_developpeur("python")
type_developpeur("java")
type_developpeur("reactjs")
type_developpeur("C++")
