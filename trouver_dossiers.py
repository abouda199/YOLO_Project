# test_chemins.py
import os

print("🔍 TEST DES CHEMINS ABSOLUS")

# Chemins à tester
chemins = [
    '../train',
    '../test', 
    '../../train',
    '../../test',
    'C:/Users/MSI-PRO/Desktop/ABDEL/train',
    'C:/Users/MSI-PRO/Desktop/ABDEL/test'
]

for chemin in chemins:
    existe = os.path.exists(chemin)
    print(f"{chemin} → {'✅ EXISTE' if existe else '❌ INTROUVABLE'}")
    if existe:
        # Afficher le contenu
        try:
            fichiers = os.listdir(chemin)
            print(f"   Contenu: {len(fichiers)} éléments")
            for f in fichiers[:3]:  # Premier 3 fichiers
                print(f"     - {f}")
            if len(fichiers) > 3:
                print(f"     ... et {len(fichiers)-3} autres")
        except Exception as e:
            print(f"   ❌ Erreur lecture: {e}")

print(f"\n📁 Dossier actuel: {os.getcwd()}")