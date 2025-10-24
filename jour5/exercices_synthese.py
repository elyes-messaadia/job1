# 🎯 EXERCICES DE SYNTHÈSE - JOUR 5
# Ces exercices combinent les concepts des jours 1 à 4

print("=" * 60)
print("🎯 EXERCICES DE SYNTHÈSE - JOUR 5")
print("=" * 60)

# ====================================================================
# EXERCICE 1 : Calculatrice complète
# ====================================================================
print("\n📌 EXERCICE 1 : Calculatrice Complète")
print("-" * 60)

def calculatrice():
    """Calculatrice interactive combinant tous les concepts"""
    print("Bienvenue dans la calculatrice !")
    
    while True:
        try:
            num1 = float(input("Entrez le premier nombre (ou 'q' pour quitter) : "))
            operation = input("Entrez l'opération (+, -, *, /, //, %, **) : ")
            num2 = float(input("Entrez le deuxième nombre : "))
            
            if operation == '+':
                resultat = num1 + num2
            elif operation == '-':
                resultat = num1 - num2
            elif operation == '*':
                resultat = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    print("❌ Erreur : Division par zéro !")
                    continue
                resultat = num1 / num2
            elif operation == '//':
                if num2 == 0:
                    print("❌ Erreur : Division par zéro !")
                    continue
                resultat = num1 // num2
            elif operation == '%':
                resultat = num1 % num2
            elif operation == '**':
                resultat = num1 ** num2
            else:
                print("❌ Opération invalide !")
                continue
            
            print(f"✅ Résultat : {num1} {operation} {num2} = {resultat}")
            
            continuer = input("\nAutre calcul ? (o/n) : ")
            if continuer.lower() != 'o':
                break
        except ValueError:
            break
        except Exception as e:
            print(f"❌ Erreur : {e}")

# calculatrice()  # Décommentez pour tester

# ====================================================================
# EXERCICE 2 : Analyse de texte
# ====================================================================
print("\n📌 EXERCICE 2 : Analyse de Texte")
print("-" * 60)

def analyser_texte(texte):
    """Analyse un texte et retourne diverses statistiques"""
    stats = {
        'longueur': len(texte),
        'mots': len(texte.split()),
        'voyelles': 0,
        'consonnes': 0,
        'chiffres': 0,
        'espaces': 0
    }
    
    voyelles = "aeiouAEIOU"
    
    for caractere in texte:
        if caractere in voyelles:
            stats['voyelles'] += 1
        elif caractere.isalpha():
            stats['consonnes'] += 1
        elif caractere.isdigit():
            stats['chiffres'] += 1
        elif caractere == ' ':
            stats['espaces'] += 1
    
    return stats

# Test
texte_exemple = "Python 2024 est un langage de programmation puissant !"
stats = analyser_texte(texte_exemple)
print(f"Texte : '{texte_exemple}'")
print(f"Statistiques :")
for cle, valeur in stats.items():
    print(f"  - {cle.capitalize()}: {valeur}")

# ====================================================================
# EXERCICE 3 : Générateur de motifs
# ====================================================================
print("\n📌 EXERCICE 3 : Générateur de Motifs")
print("-" * 60)

def triangle_etoiles(hauteur):
    """Affiche un triangle d'étoiles"""
    print("Triangle d'étoiles :")
    for i in range(1, hauteur + 1):
        print('*' * i)

def pyramide_chiffres(hauteur):
    """Affiche une pyramide de chiffres"""
    print("\nPyramide de chiffres :")
    for i in range(1, hauteur + 1):
        # Espaces
        print(' ' * (hauteur - i), end='')
        # Chiffres croissants
        for j in range(1, i + 1):
            print(j, end='')
        # Chiffres décroissants
        for j in range(i - 1, 0, -1):
            print(j, end='')
        print()

triangle_etoiles(5)
pyramide_chiffres(5)

# ====================================================================
# EXERCICE 4 : Gestionnaire de notes
# ====================================================================
print("\n📌 EXERCICE 4 : Gestionnaire de Notes")
print("-" * 60)

def calculer_statistiques(notes):
    """Calcule les statistiques d'une liste de notes"""
    if not notes:
        return None
    
    moyenne = sum(notes) / len(notes)
    note_min = min(notes)
    note_max = max(notes)
    
    # Compter les mentions
    mentions = {
        'Très bien': 0,
        'Bien': 0,
        'Assez bien': 0,
        'Passable': 0,
        'Insuffisant': 0
    }
    
    for note in notes:
        if note >= 16:
            mentions['Très bien'] += 1
        elif note >= 14:
            mentions['Bien'] += 1
        elif note >= 12:
            mentions['Assez bien'] += 1
        elif note >= 10:
            mentions['Passable'] += 1
        else:
            mentions['Insuffisant'] += 1
    
    return {
        'moyenne': moyenne,
        'min': note_min,
        'max': note_max,
        'mentions': mentions
    }

# Test
notes_classe = [15, 18, 12, 9, 14, 16, 11, 13, 17, 10]
stats_notes = calculer_statistiques(notes_classe)

print(f"Notes de la classe : {notes_classe}")
print(f"\nStatistiques :")
print(f"  - Moyenne : {stats_notes['moyenne']:.2f}/20")
print(f"  - Note minimale : {stats_notes['min']}/20")
print(f"  - Note maximale : {stats_notes['max']}/20")
print(f"\nRépartition des mentions :")
for mention, nombre in stats_notes['mentions'].items():
    print(f"  - {mention}: {nombre} élève(s)")

# ====================================================================
# EXERCICE 5 : Jeu du nombre mystère
# ====================================================================
print("\n📌 EXERCICE 5 : Jeu du Nombre Mystère")
print("-" * 60)

def jeu_nombre_mystere():
    """Jeu où l'utilisateur doit deviner un nombre"""
    import random
    
    nombre_mystere = random.randint(1, 100)
    tentatives = 0
    max_tentatives = 10
    
    print("🎮 Devinez le nombre entre 1 et 100 !")
    print(f"Vous avez {max_tentatives} tentatives.\n")
    
    while tentatives < max_tentatives:
        try:
            guess = int(input(f"Tentative {tentatives + 1}/{max_tentatives} : "))
            tentatives += 1
            
            if guess < nombre_mystere:
                print("📈 C'est plus !")
            elif guess > nombre_mystere:
                print("📉 C'est moins !")
            else:
                print(f"🎉 Bravo ! Vous avez trouvé en {tentatives} tentative(s) !")
                return
        except ValueError:
            print("❌ Veuillez entrer un nombre valide !")
    
    print(f"😢 Perdu ! Le nombre était {nombre_mystere}")

# jeu_nombre_mystere()  # Décommentez pour jouer

# ====================================================================
# EXERCICE 6 : Validateur de données
# ====================================================================
print("\n📌 EXERCICE 6 : Validateur de Données")
print("-" * 60)

def valider_email(email):
    """Valide un format d'email simplifié"""
    return '@' in email and '.' in email.split('@')[-1]

def valider_telephone(numero):
    """Valide un numéro de téléphone (10 chiffres)"""
    numero_nettoye = numero.replace(' ', '').replace('.', '').replace('-', '')
    return numero_nettoye.isdigit() and len(numero_nettoye) == 10

def valider_code_postal(code):
    """Valide un code postal français (5 chiffres)"""
    return code.isdigit() and len(code) == 5

# Tests
print("Tests de validation :")
print(f"  Email 'test@example.com': {valider_email('test@example.com')}")
print(f"  Email 'testexample.com': {valider_email('testexample.com')}")
print(f"  Téléphone '0612345678': {valider_telephone('0612345678')}")
print(f"  Téléphone '06 12 34 56 78': {valider_telephone('06 12 34 56 78')}")
print(f"  Code postal '75001': {valider_code_postal('75001')}")
print(f"  Code postal '7500': {valider_code_postal('7500')}")

# ====================================================================
# EXERCICE 7 : Convertisseur d'unités
# ====================================================================
print("\n📌 EXERCICE 7 : Convertisseur d'Unités")
print("-" * 60)

def convertir_temperature(valeur, unite_source, unite_cible):
    """Convertit entre Celsius, Fahrenheit et Kelvin"""
    # Convertir d'abord en Celsius
    if unite_source == 'F':
        celsius = (valeur - 32) * 5/9
    elif unite_source == 'K':
        celsius = valeur - 273.15
    else:
        celsius = valeur
    
    # Convertir en unité cible
    if unite_cible == 'F':
        return celsius * 9/5 + 32
    elif unite_cible == 'K':
        return celsius + 273.15
    else:
        return celsius

# Tests
print("Conversions de température :")
print(f"  0°C = {convertir_temperature(0, 'C', 'F'):.1f}°F")
print(f"  100°C = {convertir_temperature(100, 'C', 'K'):.1f}K")
print(f"  32°F = {convertir_temperature(32, 'F', 'C'):.1f}°C")

print("\n" + "=" * 60)
print("✅ Tous les exercices de synthèse sont terminés !")
print("=" * 60)
