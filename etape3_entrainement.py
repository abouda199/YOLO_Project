from ultralytics.nn.tasks import DetectionModel
import torch.serialization
import torch
from ultralytics import YOLO
import os

# Allowlist DetectionModel for torch.load
torch.serialization.add_safe_globals([DetectionModel])

def main():
    print(torch.cuda.is_available())
    print(torch.cuda.device_count())

    print("🚀 ÉTAPE 3 : ENTRAÎNEMENT TURBO")
    print("⏱️  Estimation: 5-10 minutes!")

    # Chemin vers le modèle YOLOv8
    model_path = 'yolov8n.pt'

    if not os.path.isfile(model_path):
        print(f"❌ {model_path} introuvable. Veuillez placer le fichier localement pour un usage offline.")
        exit()

    print("📦 Chargement du modèle...")

    try:
        model = YOLO(model_path)
        print("✅ Modèle chargé avec succès !")
    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        exit()

    dataset_yaml = 'dataset.yaml'
    if not os.path.isfile(dataset_yaml):
        print(f"⚠️ Dataset {dataset_yaml} non trouvé !")
        print("📁 Fichiers disponibles dans le dossier:")
        for file in os.listdir('.'):
            print(f"   - {file}")
        exit()

    print(f"📊 Utilisation du dataset: {dataset_yaml}")

    print("🎯 Début de l'entraînement...")
    try:
        results = model.train(
            data=dataset_yaml,
            epochs=10,
            imgsz=640,
            batch=8,
            device="0",  # ou '0' si tu as un GPU
            project="custom_runs",  # Custom directory for saving results
            name="my_training",     # Subdirectory name
            verbose=True
        )
        print("✅ Entraînement terminé avec succès !")
        print(f"📈 Résultats sauvegardés dans: {os.path.join('runs', 'detect', 'train')}")
    except Exception as e:
        print(f"❌ Erreur pendant l'entraînement: {e}")

if __name__ == "__main__":
    main()