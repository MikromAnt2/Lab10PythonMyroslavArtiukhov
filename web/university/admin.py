from django.contrib import admin
from .models import Student, Subject, Exam


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = (
        "student_id",
        "last_name",
        "first_name",
        "patronymic",
        "faculty",
        "group_name",
        "course",
        "is_headman",
    )
    list_filter = ("faculty", "course", "group_name", "is_headman")
    search_fields = ("last_name", "first_name", "patronymic", "phone")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("subject_id", "name", "hours_per_semester", "semesters_count")
    search_fields = ("name",)


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ("exam_id", "exam_date", "student", "subject", "grade")
    list_filter = ("exam_date", "subject", "grade")
    search_fields = ("student__last_name", "student__first_name", "subject__name")
