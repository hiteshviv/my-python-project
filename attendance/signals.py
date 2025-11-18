from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Student
from attendance.trainer_script import train_lbph_model

@receiver(post_save, sender=Student)
def auto_train_after_student_save(sender, instance, created, **kwargs):
    if created:
        print("🧠 Auto-Training triggered after adding:", instance.roll_no)
        train_lbph_model()
        print("✅ Auto-Training completed!")
