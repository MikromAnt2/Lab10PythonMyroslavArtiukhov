from django.shortcuts import render
from .models import Student, Subject, Exam


def index(request):
    students = Student.objects.all().order_by("student_id")
    subjects = Subject.objects.all().order_by("subject_id")
    exams = Exam.objects.select_related("student", "subject").order_by("exam_id")

    context = {
        "project_name": "Лабораторна робота 10. Django + PostgreSQL",
        "student_fio": "Артюхов Мирослав Юрійович",
        "student_group": "ІПЗ-22007Б",
        "students": students,
        "subjects": subjects,
        "exams": exams,
    }
    return render(request, "university/index.html", context)
