from django.db import models
from django.contrib.auth.models import User


class Administrator(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE
    )
    employee_id = models.CharField(max_length=20, unique=True)
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.user.get_full_name()


class Facilitator(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE
    )
    facilitator_id = models.CharField(max_length=20, unique=True)
    qualification = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.user.get_full_name()


class Assessor(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE
    )
    assessor_id = models.CharField(max_length=20, unique=True)
    specialization = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=15)

    def __str__(self):
        return self.user.get_full_name()


class Student(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE
    )
    student_id = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    contact_number = models.CharField(max_length=15)
    address = models.TextField()

    facilitator = models.ForeignKey(
        Facilitator,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.user.get_full_name()


class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)

    facilitator = models.ForeignKey(
        Facilitator, on_delete=models.SET_NULL,
        null=True, blank=True
    )

    def __str__(self):
        return self.name


class Assessment(models.Model):
    title = models.CharField(max_length=100)
    subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE
    )
    assessor = models.ForeignKey(
        Assessor, on_delete=models.CASCADE
    )
    date = models.DateField()
    total_marks = models.PositiveIntegerField()

    def __str__(self):
        return self.title


class Result(models.Model):
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE
    )
    assessment = models.ForeignKey(
        Assessment, on_delete=models.CASCADE
    )
    marks_obtained = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.student} - {self.assessment}"