import cv2
import os
import json
import re
from django.conf import settings

# ✅ Correct paths
TRAINER_PATH = os.path.join(settings.BASE_DIR, 'attendance', 'trainer', 'trainer.yml')
LABELS_JSON_PATH = os.path.join(settings.BASE_DIR, 'attendance', 'trainer', 'label_mapping.json')
CASCADE_PATH = os.path.join(settings.BASE_DIR, 'attendance', 'haarcascade_frontalface_default.xml')

# ✅ Initialize LBPH Recognizer
try:
    recognizer = cv2.face.LBPHFaceRecognizer_create()
except Exception as e:
    print("⚠️ OpenCV face module not available:", e)
    recognizer = None

# ✅ Load trained model
if recognizer is not None:
    if os.path.exists(TRAINER_PATH):
        recognizer.read(TRAINER_PATH)
        print(f"✅ Loaded trainer model: {TRAINER_PATH}")
    else:
        print(f"⚠️ Trainer file not found at {TRAINER_PATH}")

# ✅ Load Cascade
if os.path.exists(CASCADE_PATH):
    face_cascade = cv2.CascadeClassifier(CASCADE_PATH)
else:
    print(f"⚠️ Haarcascade not found at {CASCADE_PATH}")
    face_cascade = None

# ✅ Load JSON label mapping
label_map = {}
if os.path.exists(LABELS_JSON_PATH):
    with open(LABELS_JSON_PATH, "r") as f:
        raw_map = json.load(f)
        label_map = {int(k): v for k, v in raw_map.items()}
else:
    print("⚠️ label_mapping.json not found!")


# ✅ MAIN RECOGNITION FUNCTION
def recognize_face_from_frame(frame):
    """
    Returns:
        (roll_no, confidence)
    """

    if recognizer is None or face_cascade is None:
        return ("Unknown", 9999)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.2,
        minNeighbors=5
    )

    best_roll = "Unknown"
    best_conf = 9999

    for (x, y, w, h) in faces:

        id_, conf = recognizer.predict(gray[y:y + h, x:x + w])
        label_text = label_map.get(id_, "Unknown")

        print("📸 Faces detected:", len(faces))
        print("🎯 Predicted ID:", id_, "Confidence:", conf)
        print("📛 Raw Label:", label_text)

        if label_text != "Unknown":
            roll_raw = label_text.split("_")[0]
            roll_clean = re.sub(r"\D", "", roll_raw)
            best_roll = roll_clean

        if conf < best_conf:
            best_conf = conf

    print("✅ FINAL CLEAN ROLL:", best_roll)
    return (best_roll, best_conf)
