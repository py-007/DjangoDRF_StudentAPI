from django.urls import path
from . import views

urlpatterns = [
    path('students/',views.students_view),
    path('student/<int:id>',views.student_details),
]