from django.db import models


class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    last_name = models.CharField(max_length=50)
    first_name = models.CharField(max_length=50)
    patronymic = models.CharField(max_length=50, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    phone = models.CharField(max_length=20)
    course = models.SmallIntegerField()
    faculty = models.CharField(max_length=50)
    group_name = models.CharField(max_length=20)
    is_headman = models.BooleanField(default=False)

    class Meta:
        managed = False
        db_table = "students"
        verbose_name = "Студент"
        verbose_name_plural = "Студенти"

    def __str__(self):
        return f"{self.last_name} {self.first_name} ({self.group_name})"


class Subject(models.Model):
    subject_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    hours_per_semester = models.SmallIntegerField()
    semesters_count = models.SmallIntegerField()

    class Meta:
        managed = False
        db_table = "subjects"
        verbose_name = "Дисципліна"
        verbose_name_plural = "Дисципліни"

    def __str__(self):
        return self.name


class Exam(models.Model):
    exam_id = models.AutoField(primary_key=True)
    exam_date = models.DateField()
    student = models.ForeignKey(
        Student,
        models.DO_NOTHING,
        db_column="student_id",
        related_name="exams",
    )
    subject = models.ForeignKey(
        Subject,
        models.DO_NOTHING,
        db_column="subject_id",
        related_name="exams",
    )
    grade = models.SmallIntegerField()

    class Meta:
        managed = False
        db_table = "exams"
        verbose_name = "Екзамен"
        verbose_name_plural = "Екзамени"

    def __str__(self):
        return f"{self.exam_date}: {self.student} – {self.subject} ({self.grade})"
