# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q

from .models import Student
from courses.models import Enrollment
from .forms import StudentForm, StudentSearchForm


def student_list(request):

    form = StudentSearchForm(request.GET or None)

    students = Student.objects.select_related(
        "department"
    ).order_by("full_name", "roll_number")

    if form.is_valid():

        q = form.cleaned_data["q"]

        department = form.cleaned_data["department"]

        if q:

            students = students.filter(
                Q(full_name__icontains=q) |
                Q(email__icontains=q) |
                Q(roll_number__icontains=q)
            )

        if department:

            students = students.filter(
                department=department
            )

    context = {
        "students": students,
        "total_students": students.count(),
        "form": form,
    }

    return render(
        request,
        "students/student_list.html",
        context
    )


def student_detail(request, pk):

    student = get_object_or_404(
        Student.objects.select_related("department"),
        pk=pk
    )

    enrollments = Enrollment.objects.filter(
        student=student
    ).select_related("course").order_by("enrolled_at")

    return render(
        request,
        "students/student_detail.html",
        {
            "student": student,
            "enrollments": enrollments,
        }
    )


def student_create(request):

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect("students:list")

    else:

        form = StudentForm()

    return render(
        request,
        "students/student_form.html",
        {"form": form}
    )


def student_update(request, pk):

    student = get_object_or_404(
        Student,
        pk=pk
    )

    if request.method == "POST":

        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect(
                "students:detail",
                pk=student.pk
            )

    else:

        form = StudentForm(instance=student)

    return render(
        request,
        "students/student_form.html",
        {
            "form": form,
            "student": student
        }
    )
