# FICHE MÉMO - PYTHON (JOURS 1-4)
# Consultez ce fichier pour un rappel rapide des concepts essentiels

print("=" * 70)
print("         📖 FICHE MÉMO - PYTHON (JOURS 1-4)         ")
print("=" * 70)

print("\n🔹 VARIABLES ET TYPES")
print("-" * 70)
print("""
    nombre = 42                  # int (entier)
    decimal = 3.14               # float (décimal)
    texte = "Hello"              # str (chaîne)
    booleen = True               # bool (booléen)
""")

print("\n🔹 OPÉRATEURS ARITHMÉTIQUES")
print("-" * 70)
print("""
    +   Addition               10 + 3 = 13
    -   Soustraction          10 - 3 = 7
    *   Multiplication        10 * 3 = 30
    /   Division              10 / 3 = 3.333...
    //  Division entière      10 // 3 = 3
    %   Modulo (reste)        10 % 3 = 1
    **  Puissance             2 ** 3 = 8
""")

print("\n🔹 OPÉRATEURS DE COMPARAISON")
print("-" * 70)
print("""
    ==  Égal à
    !=  Différent de
    <   Inférieur à
    >   Supérieur à
    <=  Inférieur ou égal
    >=  Supérieur ou égal
""")

print("\n🔹 OPÉRATEURS LOGIQUES")
print("-" * 70)
print("""
    and    ET logique         (x > 0 and x < 10)
    or     OU logique         (x == 1 or x == 2)
    not    NON logique        not(x > 10)
""")

print("\n🔹 STRINGS (CHAÎNES)")
print("-" * 70)
print("""
    len("Python")              # Longueur : 6
    "Python".upper()           # PYTHON
    "Python".lower()           # python
    "Python"[0]                # P (premier caractère)
    "Python"[-1]               # n (dernier caractère)
    "Python"[::-1]             # nohtyP (inversion)
    "e" in "Python"            # False
""")

print("\n🔹 CONDITIONS (if/elif/else)")
print("-" * 70)
print("""
    if condition1:
        # Code si condition1 est vraie
    elif condition2:
        # Code si condition2 est vraie
    else:
        # Code sinon
        
    Exemple:
        if age >= 18:
            print("Majeur")
        else:
            print("Mineur")
""")

print("\n🔹 BOUCLE FOR")
print("-" * 70)
print("""
    for i in range(10):          # 0 à 9
        print(i)
        
    for i in range(1, 11):       # 1 à 10
        print(i)
        
    for i in range(0, 20, 2):    # 0, 2, 4, ..., 18
        print(i)
""")

print("\n🔹 BOUCLE WHILE")
print("-" * 70)
print("""
    i = 0
    while i < 10:
        print(i)
        i += 1
""")

print("\n🔹 FONCTIONS")
print("-" * 70)
print("""
    def ma_fonction():
        print("Hello")
    
    def addition(a, b):
        return a + b
    
    def saluer(nom="Invité"):
        print(f"Bonjour {nom}")
    
    # Appels
    ma_fonction()
    resultat = addition(5, 3)
    saluer("Alice")
""")

print("\n🔹 ASTUCES PRATIQUES")
print("-" * 70)
print("""
    # Pair/Impair
    nombre % 2 == 0              # Pair
    
    # Opérateurs raccourcis
    x += 1                       # x = x + 1
    x *= 2                       # x = x * 2
    
    # Affichage sur même ligne
    print(i, end=" ")
    
    # Répétition
    print("=" * 50)
    
    # Conversion
    int("42")
    float("3.14")
    str(42)
""")

print("\n🔹 ERREURS COURANTES À ÉVITER")
print("-" * 70)
print("""
    ❌ if x = 5:                ✅ if x == 5:
    ❌ range(10, 0)             ✅ range(10, 0, -1)
    ❌ "5" + 3                  ✅ int("5") + 3
    ❌ input() / 2              ✅ int(input()) / 2
""")

print("\n🔹 POINTS CLÉS À RETENIR")
print("-" * 70)
print("""
    1. L'indentation est OBLIGATOIRE (4 espaces)
    2. Python est sensible à la casse (age ≠ Age)
    3. Les index commencent à 0
    4. input() retourne toujours une string
    5. range(n) va de 0 à n-1 (pas jusqu'à n!)
    6. Division / donne float, // donne int
    7. return termine la fonction
""")

print("\n🔹 EXERCICES CLASSIQUES")
print("-" * 70)
print("""
    # Vérifier si nombre premier
    def est_premier(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    # FizzBuzz
    for i in range(1, 101):
        if i % 15 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)
""")

print("\n" + "=" * 70)
print("         💪 Bonne révision et bon courage! 🚀         ")
print("=" * 70)
