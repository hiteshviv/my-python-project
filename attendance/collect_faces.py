import cv2
import os

# === Ask for student details ===
name = input("Enter Student Name: ").strip()
roll_no = input("Enter Roll Number: ").strip()

# === Folder where dataset will be stored ===
dataset_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dataset")
person_folder = os.path.join(dataset_path, f"{roll_no}_{name}")

# === Create folder if not exists ===
os.makedirs(person_folder, exist_ok=True)
print(f"📁 Images will be saved to: {person_folder}")

# === Initialize Haar Cascade ===
cascade_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "haarcascade_frontalface_default.xml")
face_cascade = cv2.CascadeClassifier(cascade_path)

# === Try to access camera using multiple backends ===
cap = None
for backend in [cv2.CAP_DSHOW, cv2.CAP_MSMF, cv2.CAP_VFW, cv2.CAP_ANY]:
    cap = cv2.VideoCapture(0, backend)
    if cap.isOpened():
        print(f"✅ Camera opened successfully using backend {backend}")
        break

if not cap or not cap.isOpened():
    print("❌ Failed to access camera. Try connecting another webcam or restarting.")
    exit()

count = 0
num_samples = 25  # Number of images to capture

print("📸 Capturing faces... Look at the camera and stay still.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("❌ Failed to grab frame. Try restarting the program.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in faces:
        count += 1
        face_img = gray[y:y+h, x:x+w]
        file_name = os.path.join(person_folder, f"{count}.jpg")
        cv2.imwrite(file_name, face_img)

        # draw rectangle for preview
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, f"Image {count}/{num_samples}", (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

        print(f"✅ Captured image {count}")

    cv2.imshow("Capturing Faces (Press 'q' to quit)", frame)

    # stop if user presses 'q' or enough samples are taken
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("🛑 Capture stopped by user.")
        break
    elif count >= num_samples:
        print("📦 Dataset collection complete.")
        break

cap.release()
cv2.destroyAllWindows()

print(f"✅ {count} images saved for {name} (Roll No: {roll_no})")
print("You can now run: python attendance/train_faces.py")
