import cv2
import os
from django.conf import settings

def capture_student_faces(roll_no, name):
    # Create student dataset directory
    dataset_dir = os.path.join(settings.BASE_DIR, "attendance", "dataset")
    person_dir = os.path.join(dataset_dir, f"{roll_no}_{name}")
    os.makedirs(person_dir, exist_ok=True)

    cascade_path = os.path.join(settings.BASE_DIR, "attendance", "haarcascade_frontalface_default.xml")
    face_cascade = cv2.CascadeClassifier(cascade_path)

    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        return False, "Camera failed to open"

    count = 0
    num_samples = 20

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            count += 1
            face_img = gray[y:y+h, x:x+w]
            cv2.imwrite(os.path.join(person_dir, f"{count}.jpg"), face_img)

        if count >= num_samples:
            break

    cap.release()
    return True, f"{count} samples collected"
