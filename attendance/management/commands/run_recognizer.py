from django.core.management.base import BaseCommand
from attendance.models import Student, Attendance
import cv2, numpy as np, face_recognition
from datetime import date

class Command(BaseCommand):
    help = "Run face recognizer and mark attendance"

    def handle(self, *args, **options):
        students = Student.objects.exclude(face_encoding__isnull=True)
        encodings = []
        rollnos = []
        for s in students:
            enc = s.get_encoding()
            if enc:
                encodings.append(np.array(enc))
                rollnos.append(s.roll_no)

        cam = cv2.VideoCapture(0)
        marked_today = set()
        while True:
            ret, frame = cam.read()
            if not ret:
                print("❌ Camera not available")
                break

            small = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
            rgb = small[:, :, ::-1]

            faces = face_recognition.face_locations(rgb)
            face_encs = face_recognition.face_encodings(rgb, faces)

            names = []
            for fe in face_encs:
                matches = face_recognition.compare_faces(encodings, fe, tolerance=0.5)
                face_dist = face_recognition.face_distance(encodings, fe)
                name = "Unknown"

                if True in matches:
                    best_idx = np.argmin(face_dist)
                    roll = rollnos[best_idx]
                    student = Student.objects.get(roll_no=roll)
                    today = date.today()
                    if student.roll_no not in marked_today:
                        att, created = Attendance.objects.get_or_create(
                            student=student, date=today,
                            defaults={'status': 'Present'}
                        )
                        if created:
                            print(f"✅ Marked {student.name} present")
                        else:
                            print(f"ℹ️ {student.name} already marked")
                        marked_today.add(student.roll_no)
                    name = f"{student.name} ({student.roll_no})"
                names.append(name)

            # Draw rectangles and names
            for (top, right, bottom, left), name in zip(faces, names):
                top *= 4; right *= 4; bottom *= 4; left *= 4
                cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                cv2.putText(frame, name, (left, top - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 255, 0), 2)

            cv2.imshow("Recognition - Press Q to Quit", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cam.release()
        cv2.destroyAllWindows()
