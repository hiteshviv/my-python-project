from django.db import models
import json

# ============================
# ✅ Student Model
# ============================
class Student(models.Model):
    name = models.CharField(max_length=150)
    roll_no = models.CharField(max_length=10, unique=True, editable=False)
    image = models.ImageField(upload_to='student_images/')  # Single photo for recognition
    face_encoding = models.TextField(blank=True, null=True)  # JSON encoded face vector
    created_at = models.DateTimeField(auto_now_add=True)

    def set_encoding(self, encoding):
        """Store face encoding as JSON list of floats"""
        self.face_encoding = json.dumps([float(x) for x in encoding])

    def get_encoding(self):
        """Retrieve face encoding as Python list"""
        if not self.face_encoding:
            return None
        return [float(x) for x in json.loads(self.face_encoding)]

    def __str__(self):
        return f"{self.roll_no} - {self.name}"


# ============================
# ✅ Attendance Model
# ============================
class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField(auto_now_add=True)
    status = models.CharField(max_length=10, default='Present')

    class Meta:
        unique_together = ('student', 'date')  # Prevent duplicate attendance

    def __str__(self):
        return f"{self.student.name} - {self.date}"
