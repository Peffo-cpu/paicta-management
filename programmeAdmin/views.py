from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import (
    Student,
    Facilitator,
    Assessor,
    Administrator,
    Subject,
    Assessment,
    Result
)


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("dashboard")

        messages.error(request, "Invalid username or password.")

    return render(request, "management/login.html")


@login_required
def dashboard(request):
    user = request.user

    if user.is_superuser or Administrator.objects.filter(user=user).exists():
        role = "Administrator"

    elif Facilitator.objects.filter(user=user).exists():
        role = "Facilitator"

    elif Assessor.objects.filter(user=user).exists():
        role = "Assessor"

    elif Student.objects.filter(user=user).exists():
        role = "Student"

    else:
        role = "Unknown"

    context = {
        "role": role,
        "total_students": Student.objects.count(),
        "total_facilitators": Facilitator.objects.count(),
        "total_assessors": Assessor.objects.count(),
        "total_subjects": Subject.objects.count(),
    }

    return render(
        request,
        "management/dashboard.html",
        context
    )


@login_required
def students(request):
    if not (
        request.user.is_superuser
        or Administrator.objects.filter(user=request.user).exists()
        or Facilitator.objects.filter(user=request.user).exists()
    ):
        return redirect("dashboard")

    student_list = Student.objects.select_related(
        "user", "facilitator__user"
    )

    return render(
        request,
        "management/students.html",
        {"students": student_list}
    )


@login_required
def facilitators(request):
    if not (
        request.user.is_superuser
        or Administrator.objects.filter(user=request.user).exists()
    ):
        return redirect("dashboard")

    facilitator_list = Facilitator.objects.select_related("user")

    return render(
        request,
        "management/facilitators.html",
        {"facilitators": facilitator_list}
    )


@login_required
def assessors(request):
    if not (
        request.user.is_superuser
        or Administrator.objects.filter(user=request.user).exists()
    ):
        return redirect("dashboard")

    assessor_list = Assessor.objects.select_related("user")

    return render(
        request,
        "management/assessors.html",
        {"assessors": assessor_list}
    )


@login_required
def administrators(request):
    if not request.user.is_superuser:
        return redirect("dashboard")

    admin_list = Administrator.objects.select_related("user")

    return render(
        request,
        "management/administrators.html",
        {"administrators": admin_list}
    )


@login_required
def results(request):
    student = Student.objects.filter(user=request.user).first()

    if student:
        result_list = Result.objects.filter(
            student=student
        ).select_related("assessment__subject")
    elif (
        request.user.is_superuser
        or Administrator.objects.filter(user=request.user).exists()
        or Assessor.objects.filter(user=request.user).exists()
    ):
        result_list = Result.objects.select_related(
            "student__user",
            "assessment__subject"
        )
    else:
        return redirect("dashboard")

    return render(
        request,
        "management/results.html",
        {"results": result_list}
    )


def logout_view(request):
    logout(request)
    return redirect("login")