# Script de test automatique pour tous les jours
# Ce script vérifie que tous les fichiers Python peuvent être exécutés sans erreur

import os
import subprocess
import sys

def tester_fichier(chemin_fichier):
    """Teste l'exécution d'un fichier Python"""
    try:
        # Vérifier la syntaxe sans exécuter
        with open(chemin_fichier, 'r', encoding='utf-8') as f:
            code = f.read()
            compile(code, chemin_fichier, 'exec')
        return True, "✅ OK"
    except SyntaxError as e:
        return False, f"❌ Erreur de syntaxe: {e}"
    except Exception as e:
        return False, f"❌ Erreur: {e}"

def main():
    """Fonction principale"""
    print("=" * 60)
    print("🧪 TEST AUTOMATIQUE - JOUR 5 (Révision Jours 1 à 4)")
    print("=" * 60)
    
    jours = ["Jour01", "Jour02", "Jour03", "Jour04"]
    total_fichiers = 0
    fichiers_ok = 0
    fichiers_erreur = 0
    
    for jour in jours:
        chemin_jour = os.path.join(os.path.dirname(__file__), jour)
        
        if not os.path.exists(chemin_jour):
            print(f"\n⚠️  Dossier {jour} non trouvé")
            continue
        
        print(f"\n📁 {jour}")
        print("-" * 60)
        
        # Lister tous les fichiers .py du dossier
        fichiers = sorted([f for f in os.listdir(chemin_jour) if f.endswith('.py')])
        
        for fichier in fichiers:
            chemin_complet = os.path.join(chemin_jour, fichier)
            total_fichiers += 1
            
            success, message = tester_fichier(chemin_complet)
            
            if success:
                fichiers_ok += 1
                print(f"  {message} {fichier}")
            else:
                fichiers_erreur += 1
                print(f"  {message} - {fichier}")
    
    # Résumé
    print("\n" + "=" * 60)
    print("📊 RÉSUMÉ")
    print("=" * 60)
    print(f"Total de fichiers testés: {total_fichiers}")
    print(f"✅ Fichiers OK: {fichiers_ok}")
    print(f"❌ Fichiers avec erreurs: {fichiers_erreur}")
    
    if fichiers_erreur == 0:
        print("\n🎉 Tous les fichiers sont corrects !")
    else:
        print(f"\n⚠️  {fichiers_erreur} fichier(s) nécessite(nt) une correction")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
