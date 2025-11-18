from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Search + Profile
    path('search_student/', views.search_student, name='search_student'),
    path('student/<str:roll_no>/', views.student_profile, name='student_profile'),

    # Attendance
    path('today/', views.today_attendance, name='today_attendance'),
    path('report/', views.attendance_report, name='attendance_report'),

    # ✅ THIS IS THE IMPORTANT ONE (fixes your error)
    path('capture/', views.capture_page, name='capture'),

    # Face recognition
    path('recognize_face/', views.mark_attendance, name='mark_attendance'),

    # API
    path('attendance_data/', views.attendance_data, name='attendance_data'),
    path('add_student/', views.add_student, name='add_student'),
]
