# Register your models here.
from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "full_name",
        "email",
        "roll_number",
        "department",
        "is_active",
        "joined_at",
    )

    list_filter = (
        "department",
        "is_active",
    )

    search_fields = (
        "full_name",
        "email",
        "roll_number",
    )

    ordering = ("full_name",)

    readonly_fields = ("joined_at",)