# installation.py
import subprocess
import sys

print("🚀 ÉTAPE 1 : INSTALLATION DES DÉPENDANCES")

packages = ['ultralytics', 'opencv-python', 'torch', 'torchvision']

for package in packages:
    print(f"📦 Installation de {package}...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', package, '--user'])
        print(f"✅ {package} installé")
    except:
        print(f"⚠️  Problème avec {package}")

print("🎉 Installation terminée!")
print("➡️  Lancez: python etape2_conversion.py")