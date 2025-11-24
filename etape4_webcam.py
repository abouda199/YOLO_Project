from ultralytics import YOLO
import cv2
import torch
import os

def main():
    print("🎥 TEST WEBCAM - YOLOv8")
    print(f"CUDA disponible : {torch.cuda.is_available()}")

    # Chemin vers le modèle entraîné
    model_path = r"C:\Users\MSI-PRO\Desktop\ABDEL\custom_runs\my_training2\weights\best.pt"
    if not os.path.exists(model_path):
        print(f"⚠️ Modèle entraîné non trouvé à l'emplacement : {model_path}")
        return

    print(f"📦 Chargement du modèle: {model_path}")
    try:
        model = YOLO(model_path)
        print("✅ Modèle chargé avec succès !")
    except Exception as e:
        print(f"❌ Erreur lors du chargement du modèle: {e}")
        return

    # Ouvrir la webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("❌ Webcam non détectée !")
        return

    print("🚀 Webcam démarrée ! Appuie sur 'q' pour quitter.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Impossible de lire l’image de la webcam")
            break

        # Prédiction
        results = model.predict(
            frame,
            imgsz=640,
            conf=0.5,
            device=0 if torch.cuda.is_available() else 'cpu'
        )

        # Annoter l'image
        annotated_frame = results[0].plot()

        # Afficher
        cv2.imshow("YOLOv8 - Détection Temps Réel", annotated_frame)

        # Quitter si 'q' est pressé
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("👋 Webcam fermée")

if __name__ == "__main__":
    main()