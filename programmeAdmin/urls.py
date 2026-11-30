from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("dashboard/", views.dashboard, name="dashboard"),

    path("students/", views.students, name="students"),
    path("facilitators/", views.facilitators, name="facilitators"),
    path("assessors/", views.assessors, name="assessors"),
    path("administrators/", views.administrators, name="administrators"),

    path("results/", views.results, name="results"),
    path("logout/", views.logout_view, name="logout"),
]