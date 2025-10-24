def calcule(num1, operator, num2):
    """
    Fonction qui effectue une opération mathématique
    
    Args:
        num1: Premier nombre
        operator: Opérateur (+, -, *, /, %)
        num2: Deuxième nombre
    
    Returns:
        Le résultat de l'opération
    """
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "Erreur: Division par zéro"
    elif operator == '%':
        if num2 != 0:
            return num1 % num2
        else:
            return "Erreur: Modulo par zéro"
    else:
        return "Opérateur non valide"


# Tests de la fonction
print(calcule(10, '+', 5))
print(calcule(10, '-', 5))
print(calcule(10, '*', 5))
print(calcule(10, '/', 5))
print(calcule(10, '%', 3))
