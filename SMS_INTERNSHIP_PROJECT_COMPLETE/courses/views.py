# Create your views here.
from django.shortcuts import render
from django.db.models import Count

from .models import Course


def course_list(request):

    courses = Course.objects.select_related(
        "department"
    ).annotate(
        enrollment_count=Count("enrollments")
    ).order_by("title")

    return render(
        request,
        "courses/course_list.html",
        {"courses": courses}
    )