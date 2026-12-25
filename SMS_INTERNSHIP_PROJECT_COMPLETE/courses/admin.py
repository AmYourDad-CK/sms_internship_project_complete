# Register your models here.
from django.contrib import admin

from .models import Course, Enrollment


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "code",
        "department",
        "credit_hours",
        "created_at",
    )

    list_filter = (
        "department",
        "credit_hours",
    )

    search_fields = (
        "title",
        "code",
    )


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "student",
        "course",
        "status",
        "enrolled_at",
    )

    list_filter = (
        "status",
        "course",
    )

    search_fields = (
        "student__full_name",
        "course__title",
    )

    readonly_fields = ("enrolled_at",)
