# Create your views here.
from django.shortcuts import render, redirect
from django.db.models import Count

from .models import Department


def department_list(request):

    departments = Department.objects.annotate(
        student_count=Count("students", distinct=True),
        course_count=Count("courses", distinct=True)
    ).order_by("name")

    return render(
        request,
        "departments/department_list.html",
        {"departments": departments}
    )


def department_create(request):

    values = {
        "name": "",
        "code": "",
        "description": "",
    }

    errors = {}

    if request.method == "POST":

        values = {
            "name": request.POST.get("name", "").strip(),
            "code": request.POST.get("code", "").strip(),
            "description": request.POST.get("description", "").strip(),
        }

        name = values["name"]
        code = values["code"]

        if not name:
            errors["name"] = "Name is required."

        elif len(name) > 100:
            errors["name"] = "Maximum 100 characters."

        elif Department.objects.filter(name__iexact=name).exists():
            errors["name"] = "Department name already exists."

        if not code:
            errors["code"] = "Code is required."

        elif len(code) > 20:
            errors["code"] = "Maximum 20 characters."

        elif Department.objects.filter(code__iexact=code).exists():
            errors["code"] = "Department code already exists."

        if not errors:

            Department.objects.create(
                name=name,
                code=code,
                description=values["description"]
            )

            return redirect("departments:list")

    return render(
        request,
        "departments/department_form.html",
        {
            "values": values,
            "errors": errors
        }
    )