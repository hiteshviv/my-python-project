import cv2
import os
import numpy as np
from PIL import Image
import json
import pickle

# Paths
dataset_path = 'dataset'
trainer_dir = 'trainer'
trainer_path = os.path.join(trainer_dir, 'trainer.yml')

# Create LBPH recognizer and Haar cascade
recognizer = cv2.face.LBPHFaceRecognizer_create()
detector = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')


def getImagesAndLabels(path):
    imagePaths = [os.path.join(root, file)
                  for root, dirs, files in os.walk(path)
                  for file in files if file.lower().endswith(('png', 'jpg', 'jpeg'))]

    faces = []
    ids = []
    name_to_id = {}
    id_to_name = {}
    current_id = 0

    for imagePath in imagePaths:
        name = os.path.basename(os.path.dirname(imagePath))

        # Map each folder name to a numeric ID
        if name not in name_to_id:
            name_to_id[name] = current_id
            id_to_name[current_id] = name
            current_id += 1

        # Load image in grayscale
        pil_img = Image.open(imagePath).convert('L')
        img_numpy = np.array(pil_img, 'uint8')

        # Use numeric ID only
        numeric_id = int(name_to_id[name])
        faces.append(img_numpy)
        ids.append(numeric_id)

    print("🧩 Name-to-ID mapping:", id_to_name)
    return faces, ids, name_to_id, id_to_name


print("🔍 Training faces. Please wait...")

faces, ids, name_to_id, id_to_name = getImagesAndLabels(dataset_path)

# ✅ Convert to numpy array of integers
ids = np.array(ids, dtype=np.int32)

# Train the recognizer
recognizer.train(faces, ids)

# Create folder if not exists
os.makedirs(trainer_dir, exist_ok=True)

# Save the trained model
recognizer.write(trainer_path)

# Save both mappings
with open(os.path.join(trainer_dir, 'name_map.json'), 'w') as f:
    json.dump(id_to_name, f)

with open('labels.pkl', 'wb') as f:
    pickle.dump(name_to_id, f)

print("✅ Training complete!")
print(f"📁 Model saved at: {trainer_path}")
print("📁 Label mapping saved at: labels.pkl")
