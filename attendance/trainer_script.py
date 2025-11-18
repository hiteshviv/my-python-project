import cv2
import os
import numpy as np
from PIL import Image
import pickle
import json


def train_lbph_model():
    """
    Trains LBPH using attendance/dataset folder.
    Saves:
        attendance/trainer/trainer.yml
        attendance/trainer/labels.pkl
        attendance/trainer/label_mapping.json
    """

    ATTENDANCE_DIR = os.path.dirname(os.path.abspath(__file__))

    dataset_path = os.path.join(ATTENDANCE_DIR, "dataset")
    trainer_dir = os.path.join(ATTENDANCE_DIR, "trainer")
    trainer_path = os.path.join(trainer_dir, "trainer.yml")
    labels_pkl_path = os.path.join(trainer_dir, "labels.pkl")
    labels_json_path = os.path.join(trainer_dir, "label_mapping.json")
    cascade_path = os.path.join(ATTENDANCE_DIR, "haarcascade_frontalface_default.xml")

    os.makedirs(trainer_dir, exist_ok=True)

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    face_cascade = cv2.CascadeClassifier(cascade_path)

    current_id = 0
    label_ids = {}       # folderName → id number
    id_to_label = {}     # id number → folderName
    x_train = []
    y_labels = []

    print("🧠 TRAINING STARTED")
    print("DATASET:", dataset_path)

    for root, _, files in os.walk(dataset_path):
        for file in files:
            if file.lower().endswith(("jpg", "jpeg", "png")):

                path = os.path.join(root, file)
                label = os.path.basename(root)   # e.g., "02_yash"

                if label not in label_ids:
                    label_ids[label] = current_id
                    id_to_label[current_id] = label
                    current_id += 1

                id_ = label_ids[label]

                pil_img = Image.open(path).convert("L")
                image_array = np.array(pil_img, "uint8")
                image_array = cv2.equalizeHist(image_array)
                image_array = cv2.resize(image_array, (220, 220))

                faces = face_cascade.detectMultiScale(
                    image_array,
                    scaleFactor=1.03,
                    minNeighbors=1,
                    minSize=(30, 30)
                )

                for (x, y, w, h) in faces:
                    x_train.append(image_array[y:y+h, x:x+w])
                    y_labels.append(id_)

    print("📦 Samples:", len(x_train))

    if len(x_train) == 0:
        print("❌ No faces found!")
        return False

    recognizer.train(x_train, np.array(y_labels))
    recognizer.save(trainer_path)

    # ✅ Save Python pickle (folderName → id)
    with open(labels_pkl_path, "wb") as f:
        pickle.dump(label_ids, f)

    # ✅ Save JSON (id → folderName)
    with open(labels_json_path, "w") as jf:
        json.dump(id_to_label, jf)

    print("✅ Model trained.")
    print("✅ trainer.yml saved")
    print("✅ labels.pkl saved")
    print("✅ label_mapping.json saved")

    return True


if __name__ == "__main__":
    train_lbph_model()
