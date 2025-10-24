# Job 07 - Pyramide avec l'alphabet répété

def pyramid_from_string(s):
    """Affiche une pyramide en utilisant les caractères de la chaîne s."""
    index = 0
    line_length = 1
    
    while index < len(s):
        # Calculer combien de caractères on peut afficher sur cette ligne
        chars_to_print = min(line_length, len(s) - index)
        
        # Afficher la ligne
        print(s[index:index + chars_to_print])
        
        # Passer à la ligne suivante
        index += chars_to_print
        line_length += 1

if __name__ == "__main__":
    # Créer la chaîne avec l'alphabet répété 10 fois
    alphabet = "abcdefghijklmnopqrstuvwxyz" * 10
    
    # Afficher la pyramide
    pyramid_from_string(alphabet)
