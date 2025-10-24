# Job 06 - Vérifier si un nombre est pair ou impair

def is_even(nombre):
    """Vérifie si un nombre est pair."""
    return nombre % 2 == 0

if __name__ == "__main__":
    # Demander un nombre à l'utilisateur
    nombre = int(input("Entrez un nombre: "))
    
    # Vérifier si le nombre est pair ou impair
    if is_even(nombre):
        print(f"Le nombre {nombre} est pair")
    else:
        print(f"Le nombre {nombre} est impair")
