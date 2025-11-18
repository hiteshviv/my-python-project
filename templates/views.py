import base64, cv2, numpy as np
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import os
from .models import Student, Attendance
from datetime import date

# If using LBPH
# recognizer = cv2.face.LBPHFaceRecognizer_create()
# recognizer.read(os.path.join(settings.BASE_DIR, 'trainer.yml'))

@csrf_exempt
def mark_attendance(request):
    if request.method != 'POST':
        return JsonResponse({'message': 'Invalid request'}, status=400)

    try:
        import json
        data = json.loads(request.body)
        image_data = data.get('image')

        # Decode base64 image
        header, encoded = image_data.split(',', 1)
        img_bytes = base64.b64decode(encoded)

        np_arr = np.frombuffer(img_bytes, np.uint8)
        frame = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

        # --- Face recognition logic here ---
        # Example (if using LBPH or face_recognition)
        # recognized_id = recognize_face(frame)
        # if recognized_id:
        #     student = Student.objects.get(roll_no=recognized_id)
        #     Attendance.objects.get_or_create(student=student, date=date.today())
        #     return JsonResponse({'message': f'Attendance marked for {student.name}'})
        # else:
        #     return JsonResponse({'message': 'Face not recognized'})

        # For testing before recognition setup:
        return JsonResponse({'message': 'Image received successfully (recognition pending)'})
    except Exception as e:
        return JsonResponse({'message': f'Error: {str(e)}'}, status=500)
