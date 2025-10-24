# Job 05 - Fonction calculatrice

def calcule(num1, operator, num2):
    """Fonction qui effectue une opération mathématique entre deux nombres"""
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "Erreur : Division par zéro"
    elif operator == "%":
        return num1 % num2
    else:
        return "Opérateur invalide"

# Tests de la fonction
print(calcule(10, "+", 5))   # 15
print(calcule(10, "-", 5))   # 5
print(calcule(10, "*", 5))   # 50
print(calcule(10, "/", 5))   # 2.0
print(calcule(10, "%", 3))   # 1
