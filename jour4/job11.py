def time_to_text(minutes):
    """
    Fonction qui convertit un nombre de minutes en heures et minutes
    
    Args:
        minutes: Nombre entier de minutes
    """
    heures = minutes // 60
    minutes_restantes = minutes % 60
    print(f"{heures} heures et {minutes_restantes} minutes")


# Tests de la fonction
time_to_text(150)
time_to_text(65)
time_to_text(200)
time_to_text(45)
time_to_text(120)
