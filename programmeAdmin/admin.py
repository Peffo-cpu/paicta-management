from django.contrib import admin
from .models import (
    Administrator,
    Facilitator,
    Assessor,
    Student,
    Subject,
    Assessment,
    Result
)

admin.site.register(Administrator)
admin.site.register(Facilitator)
admin.site.register(Assessor)
admin.site.register(Student)
admin.site.register(Subject)
admin.site.register(Assessment)
admin.site.register(Result)