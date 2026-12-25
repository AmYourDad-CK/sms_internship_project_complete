# Register your models here.
from django.contrib import admin
from .models import Department


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "code",
        "created_at",
    )

    search_fields = (
        "name",
        "code",
    )

    ordering = ("name",)