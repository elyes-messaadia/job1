# Guide de Révision Interactif - Jour 5
# Ce script vous aide à réviser de manière structurée

import os
import subprocess

def afficher_menu():
    """Affiche le menu principal"""
    print("\n" + "=" * 60)
    print("📚 GUIDE DE RÉVISION INTERACTIF - JOUR 5")
    print("=" * 60)
    print("\nChoisissez un jour à réviser :")
    print("  1️⃣  Jour 1 - Variables, Opérateurs, Strings")
    print("  2️⃣  Jour 2 - Boucles (for et while)")
    print("  3️⃣  Jour 3 - Conditions (if/elif/else)")
    print("  4️⃣  Jour 4 - Fonctions")
    print("  5️⃣  Tester tous les fichiers")
    print("  6️⃣  Afficher le README")
    print("  0️⃣  Quitter")
    print("=" * 60)

def lister_exercices(jour):
    """Liste les exercices d'un jour"""
    chemin_jour = f"Jour0{jour}"
    
    if not os.path.exists(chemin_jour):
        print(f"❌ Le dossier {chemin_jour} n'existe pas")
        return
    
    print(f"\n📁 Exercices du {chemin_jour}")
    print("-" * 60)
    
    fichiers = sorted([f for f in os.listdir(chemin_jour) if f.endswith('.py')])
    
    for i, fichier in enumerate(fichiers, 1):
        print(f"  {i:2d}. {fichier}")
    
    print("-" * 60)
    print("\nQue voulez-vous faire ?")
    print("  • Entrez un numéro pour exécuter un exercice")
    print("  • Tapez 'tous' pour exécuter tous les exercices")
    print("  • Tapez 'retour' pour revenir au menu")
    
    choix = input("\nVotre choix : ").strip().lower()
    
    if choix == 'retour':
        return
    elif choix == 'tous':
        for fichier in fichiers:
            executer_fichier(chemin_jour, fichier)
    elif choix.isdigit():
        num = int(choix)
        if 1 <= num <= len(fichiers):
            executer_fichier(chemin_jour, fichiers[num - 1])
        else:
            print("❌ Numéro invalide")

def executer_fichier(dossier, fichier):
    """Exécute un fichier Python"""
    chemin_complet = os.path.join(dossier, fichier)
    print(f"\n🚀 Exécution de {fichier}")
    print("=" * 60)
    
    try:
        subprocess.run(['python', chemin_complet], check=True)
    except subprocess.CalledProcessError:
        print(f"❌ Erreur lors de l'exécution de {fichier}")
    except KeyboardInterrupt:
        print("\n⚠️  Exécution interrompue par l'utilisateur")
    
    print("=" * 60)
    input("\nAppuyez sur Entrée pour continuer...")

def tester_tous():
    """Teste tous les fichiers"""
    print("\n🧪 Test de tous les fichiers...")
    try:
        subprocess.run(['python', 'test_tous_les_fichiers.py'], check=True)
    except subprocess.CalledProcessError:
        print("❌ Erreur lors du test")
    input("\nAppuyez sur Entrée pour continuer...")

def afficher_readme():
    """Affiche le README"""
    if os.path.exists('README.md'):
        with open('README.md', 'r', encoding='utf-8') as f:
            contenu = f.read()
            print("\n" + contenu)
    else:
        print("❌ Fichier README.md non trouvé")
    input("\nAppuyez sur Entrée pour continuer...")

def main():
    """Fonction principale"""
    while True:
        afficher_menu()
        choix = input("\nVotre choix : ").strip()
        
        if choix == '0':
            print("\n👋 Au revoir ! Bon courage pour vos révisions !")
            break
        elif choix in ['1', '2', '3', '4']:
            lister_exercices(int(choix))
        elif choix == '5':
            tester_tous()
        elif choix == '6':
            afficher_readme()
        else:
            print("❌ Choix invalide. Veuillez réessayer.")
            input("\nAppuyez sur Entrée pour continuer...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programme interrompu. Au revoir !")
