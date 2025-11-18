import cv2
import os
import numpy as np
from PIL import Image
import pickle

# === Paths ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(BASE_DIR, "dataset")
trainer_path = os.path.join(BASE_DIR, "trainer", "trainer.yml")
labels_path = os.path.join(BASE_DIR, "trainer", "labels.pkl")

os.makedirs(os.path.join(BASE_DIR, "trainer"), exist_ok=True)

# === Initialize recognizer ===
recognizer = cv2.face.LBPHFaceRecognizer_create()
face_cascade = cv2.CascadeClassifier(os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml"))

current_id = 0
label_ids = {}
x_train = []
y_labels = []

print("🧠 Training started...")

# === Walk through dataset folders ===
for root, dirs, files in os.walk(dataset_path):
    for file in files:
        if file.endswith(("png", "jpg", "jpeg")):
            path = os.path.join(root, file)
            label = os.path.basename(root).replace(" ", "_").lower()

            if label not in label_ids:
                label_ids[label] = current_id
                current_id += 1

            id_ = label_ids[label]
            pil_image = Image.open(path).convert("L")  # grayscale
            image_array = np.array(pil_image, "uint8")

            faces = face_cascade.detectMultiScale(image_array, scaleFactor=1.1, minNeighbors=5)
            for (x, y, w, h) in faces:
                roi = image_array[y:y+h, x:x+w]
                x_train.append(roi)
                y_labels.append(id_)

print(f"📦 Found {len(x_train)} face samples.")

if len(x_train) == 0:
    print("❌ No faces found! Make sure your dataset folder has captured images.")
else:
    recognizer.train(x_train, np.array(y_labels))
    recognizer.save(trainer_path)
    with open(labels_path, 'wb') as f:
        pickle.dump(label_ids, f)
    print("✅ Training complete! Model saved in 'trainer/trainer.yml'")
