# Job 03 - Afficher les nombres de 0 à 100 sauf 26, 37, 88

def print_numbers_except(excluded):
    """Affiche les nombres de 0 à 100 sauf ceux dans la liste excluded."""
    for i in range(101):
        if i not in excluded:
            print(i)

if __name__ == "__main__":
    # Afficher tous les nombres de 0 à 100 sauf 26, 37, 88
    print_numbers_except([26, 37, 88])
