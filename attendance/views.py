import csv
import json
import base64
import re
from datetime import date

import cv2
import numpy as np
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
from django.utils.timezone import now

from .models import Student, Attendance
from .recognizer import recognize_face_from_frame
from .face_capture import capture_student_faces
from .trainer_script import train_lbph_model


# ==============================
# ✅ Home / Dashboard
# ==============================
def home(request):
    # Main dashboard (index)
    return render(request, "attendance/index.html")


def dashboard(request):
    # If you have a separate dashboard.html, keep this
    return render(request, "attendance/dashboard.html")


# ==============================
# ✅ Capture Page
# ==============================
def capture_page(request):
    return render(request, "attendance/capture.html")


# ==============================
# ✅ Recognize Face & Mark Attendance
# ==============================
@csrf_exempt
def mark_attendance(request):
    if request.method != "POST":
        return JsonResponse({"success": False, "error": "Invalid request method"})

    try:
        data = json.loads(request.body or "{}")
        img_data = data.get("image", "")

        if not img_data:
            return JsonResponse({"success": False, "error": "No image received"})

        # Convert Base64 → OpenCV frame
        img_str = re.sub(r"^data:image/.+;base64,", "", img_data)
        img_bytes = base64.b64decode(img_str)
        frame = cv2.imdecode(np.frombuffer(img_bytes, np.uint8), cv2.IMREAD_COLOR)

        # Predict label
        predicted_label, conf = recognize_face_from_frame(frame)
        print("✅ DEBUG — Prediction:", predicted_label, "Confidence:", conf)

        # Valid LBPH prediction?
        if predicted_label != "Unknown" and conf < 90:

            # Extract roll number from "01_Name"
            roll_no = predicted_label.split("_")[0].strip()

            try:
                student = Student.objects.get(roll_no=roll_no)

                # ✅ MARK ATTENDANCE PROPERLY
                record, created = Attendance.objects.get_or_create(
                    student=student,
                    date=date.today(),
                    defaults={"status": "Present"}  # ensures status is saved
                )

                # This ensures auto_now_add time is saved correctly
                if created:
                    record.save()

                print(f"✅ ATTENDANCE MARKED FOR: {student.name} (Roll {student.roll_no})")

                return JsonResponse({
                    "success": True,
                    "name": student.name,
                    "roll_no": student.roll_no,
                    "confidence": float(conf),
                })

            except Student.DoesNotExist:
                return JsonResponse({"success": False, "error": f"Student not found for roll {roll_no}"})

        # Weak or unknown match
        return JsonResponse({
            "success": False,
            "name": "Unknown",
            "confidence": float(conf)
        })

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)})


# ==============================
# ✅ Today’s Attendance (page)
# ==============================
@login_required
def today_attendance(request):
    records = Attendance.objects.filter(date=date.today()).select_related("student")
    return render(request, "attendance/today.html", {
        "records": records,
        "today": date.today(),
    })


# ==============================
# ✅ Attendance Report + Export
# ==============================
@login_required
def attendance_report(request):
    start_date = request.GET.get("start")
    end_date = request.GET.get("end")

    records = Attendance.objects.all().select_related("student")

    if start_date and end_date:
        records = records.filter(date__range=[start_date, end_date])

    if "export" in request.GET:
        response = HttpResponse(content_type="text/csv")
        filename = f"attendance_{start_date or 'all'}_{end_date or 'all'}.csv"
        response["Content-Disposition"] = f"attachment; filename={filename}"

        writer = csv.writer(response)
        writer.writerow(["Roll No", "Name", "Date", "Time"])
        for rec in records:
            writer.writerow([rec.student.roll_no, rec.student.name, rec.date, rec.time])

        return response

    return render(request, "attendance/report.html", {
        "records": records,
        "start_date": start_date,
        "end_date": end_date,
    })


# ==============================
# ✅ Search Student
# ==============================
def search_student(request):
    query = request.GET.get("q", "").strip()

    context = {
        "query": query,
        "results": [],
        "not_found": False,
    }

    if query:
        results = Student.objects.filter(
            Q(name__icontains=query) | Q(roll_no__icontains=query)
        ).order_by("roll_no")

        # If exactly one match, take user straight to profile
        if results.count() == 1:
            return redirect("student_profile", roll_no=results.first().roll_no)

        if results.count() == 0:
            context["not_found"] = True
        else:
            context["results"] = list(results)

    return render(request, "attendance/search.html", context)


# ==============================
# ✅ Student Profile Page
# ==============================
def student_profile(request, roll_no):
    student = get_object_or_404(Student, roll_no=roll_no)

    attendance_logs = Attendance.objects.filter(student=student).order_by("-date")[:10]
    total_days = Attendance.objects.filter(student=student).count()
    present_days = total_days  # All entries are "Present"

    percentage = round((present_days / total_days) * 100, 2) if total_days > 0 else 0.0

    return render(request, "attendance/student_profile.html", {
        "student": student,
        "attendance_logs": attendance_logs,
        "percentage": percentage,
        "total_days": total_days,
        "present_days": present_days,
    })


# ==============================
# ✅ Live Attendance Data (AJAX)
# ==============================
def attendance_data(request):
    from datetime import date
    today = date.today()   # ✅ Fix: use same date as mark_attendance()

    total_students = Student.objects.count()
    present_today = Attendance.objects.filter(date=today).count()
    absent_today = total_students - present_today

    present_students = Attendance.objects.filter(date=today).select_related("student")

    students_list = []

    for rec in present_students:
        students_list.append({
            "name": rec.student.name,
            "roll_no": rec.student.roll_no,
            "time": rec.time.strftime("%I:%M %p"),
            "photo": rec.student.image.url if rec.student.image else ""
        })

    return JsonResponse({
        "total_students": total_students,
        "present_today": present_today,
        "absent_today": absent_today,
        "students": students_list
    })




# ==============================
# ✅ Add Student (+ face capture + training)
# ==============================
def add_student(request):
    if request.method == "POST":
        name = (request.POST.get("name") or "").strip()
        photo = request.FILES.get("photo")

        if not (name and photo):
            messages.error(request, "❌ Name and Photo are required.")
            return redirect("add_student")

        # ✅ Auto-generate next roll number
        last_student = Student.objects.order_by('-id').first()
        if last_student:
            try:
                next_roll = str(int(last_student.roll_no) + 1).zfill(2)
            except:
                next_roll = "01"
        else:
            next_roll = "01"

        roll_no = next_roll
        print("✅ Assigned Roll Number:", roll_no)

        # ✅ Create student in DB
        student = Student.objects.create(
            name=name,
            roll_no=roll_no,
            image=photo
        )

        # ✅ Collect real-time face dataset
        ok, msg = capture_student_faces(roll_no, name)
        print("📸 COLLECT RESULT:", msg)

        if not ok:
            messages.error(request, f"❌ Face collection failed: {msg}")
            student.delete()
            return redirect("add_student")

        # ✅ Train LBPH model after capturing faces
        trained = train_lbph_model()
        if not trained:
            messages.error(request, "❌ Training failed.")
            return redirect("add_student")

        messages.success(request, f"✅ Student added! Assigned Roll No: {roll_no}")
        return redirect("add_student")

    return render(request, "attendance/add_student.html")
