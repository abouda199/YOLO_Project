# etape2_conversion.py - VERSION POUR ABDEL/
import xml.etree.ElementTree as ET
import os
import shutil

print("🔄 ÉTAPE 2 : CONVERSION DES DONNÉES")

# Chemins CORRECTS - les données sont dans images/
train_dir = 'images/train'
test_dir = 'images/test'

print(f"🔍 TRAIN: {train_dir} → {'✅ EXISTE' if os.path.exists(train_dir) else '❌ INTROUVABLE'}")
print(f"🔍 TEST: {test_dir} → {'✅ EXISTE' if os.path.exists(test_dir) else '❌ INTROUVABLE'}")

# Créer structure YOLO
os.makedirs('datasets/images/train', exist_ok=True)
os.makedirs('datasets/images/val', exist_ok=True)
os.makedirs('datasets/labels/train', exist_ok=True)
os.makedirs('datasets/labels/val', exist_ok=True)

def convert_xml_to_yolo(xml_path, output_label_path):
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
        
        size = root.find('size')
        width = int(size.find('width').text)
        height = int(size.find('height').text)
        
        with open(output_label_path, 'w') as f:
            for obj in root.findall('object'):
                class_id = 0  # cigarette_butt
                bndbox = obj.find('bndbox')
                
                xmin = float(bndbox.find('xmin').text)
                ymin = float(bndbox.find('ymin').text)
                xmax = float(bndbox.find('xmax').text)
                ymax = float(bndbox.find('ymax').text)
                
                x_center = (xmin + xmax) / 2 / width
                y_center = (ymin + ymax) / 2 / height
                w = (xmax - xmin) / width
                h = (ymax - ymin) / height
                
                f.write(f"{class_id} {x_center:.6f} {y_center:.6f} {w:.6f} {h:.6f}\n")
        return True
    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False

# Conversion TRAIN
print("📁 Conversion TRAIN...")
train_count = 0
if os.path.exists(train_dir):
    for file in os.listdir(train_dir):
        if file.endswith('.xml'):
            base_name = file.replace('.xml', '')
            xml_path = os.path.join(train_dir, file)
            jpg_path = os.path.join(train_dir, base_name + '.jpg')
            
            if os.path.exists(jpg_path):
                label_output = f'datasets/labels/train/{base_name}.txt'
                if convert_xml_to_yolo(xml_path, label_output):
                    shutil.copy2(jpg_path, f'datasets/images/train/{base_name}.jpg')
                    train_count += 1
    print(f"✅ TRAIN: {train_count} fichiers convertis")
else:
    print("❌ Dossier TRAIN introuvable!")

# Conversion TEST
print("📁 Conversion TEST...")
val_count = 0
if os.path.exists(test_dir):
    for file in os.listdir(test_dir):
        if file.endswith('.xml'):
            base_name = file.replace('.xml', '')
            xml_path = os.path.join(test_dir, file)
            jpg_path = os.path.join(test_dir, base_name + '.jpg')
            
            if os.path.exists(jpg_path):
                label_output = f'datasets/labels/val/{base_name}.txt'
                if convert_xml_to_yolo(xml_path, label_output):
                    shutil.copy2(jpg_path, f'datasets/images/val/{base_name}.jpg')
                    val_count += 1
    print(f"✅ TEST: {val_count} fichiers convertis")
else:
    print("❌ Dossier TEST introuvable!")

# Fichier configuration
with open('dataset.yaml', 'w') as f:
    f.write("""
path: datasets
train: images/train
val: images/val
nc: 1
names: ['cigarette_butt']
""")

print("🎉 CONVERSION TERMINÉE!")
print("➡️  Lancez: python etape3_entrainement.py")