# Job 11 - Fonction qui convertit des minutes en heures et minutes

def time_to_text(minutes):
    """Fonction qui convertit un nombre de minutes en format 'X heures et Y minutes'"""
    heures = minutes // 60
    minutes_restantes = minutes % 60
    print(f"{heures} heures et {minutes_restantes} minutes")

# Tests de la fonction
time_to_text(90)      # 1 heures et 30 minutes
time_to_text(150)     # 2 heures et 30 minutes
time_to_text(45)      # 0 heures et 45 minutes
time_to_text(200)     # 3 heures et 20 minutes
time_to_text(60)      # 1 heures et 0 minutes
