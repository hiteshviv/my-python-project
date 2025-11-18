import cv2
import os

# Folder to save collected face images
dataset_path = 'dataset'
if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

# Initialize face detector
face_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Ask for user/student ID
user_id = input("Enter user ID or roll number: ")

# Start webcam
cap = cv2.VideoCapture(0)

print("Capturing faces... Press 'q' to quit.")
count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        face_img = gray[y:y + h, x:x + w]
        cv2.imwrite(f"{dataset_path}/User.{user_id}.{count}.jpg", face_img)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cv2.putText(frame, f"Images: {count}", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Collecting Faces", frame)

    # Stop conditions
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    elif count >= 50:  # Capture 50 images per person
        break

print("✅ Face collection complete!")
cap.release()
cv2.destroyAllWindows()
