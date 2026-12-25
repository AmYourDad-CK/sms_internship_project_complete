from datetime import date

from django.db.models import Count, Q, F, Avg, Sum, Min, Max
from django.db import connection
from django.test.utils import CaptureQueriesContext

from students.models import Student
from departments.models import Department
from courses.models import Course, Enrollment


def b1():
    """B1 - Retrieve all students."""
    return Student.objects.all()


def b2():
    """B2 - Retrieve only active students."""
    return Student.objects.filter(is_active=True)


def b3():
    """B3 - Retrieve students in the CS department."""
    return Student.objects.filter(department__code="CS")


def b4():
    """B4 - Alphabetical order with roll number tie-break."""
    return Student.objects.order_by("full_name", "roll_number")


def b5():
    """B5 - Students who joined after January 1 of this year."""
    return Student.objects.filter(
        joined_at__date__gt=date(date.today().year, 1, 1)
    )


def b6():
    """B6 - Find student using roll number."""
    try:
        return Student.objects.get(roll_number="CS-2024-001")
    except Student.DoesNotExist:
        return "Student not found."


def b7():
    """B7 - Case-insensitive name search."""
    return Student.objects.filter(
        full_name__icontains="ram"
    )


def b8():
    """B8 - Five most recently joined students."""
    return list(
        Student.objects.order_by("-joined_at")[:5]
    )


def i1():
    """I1 - Count students in each department."""
    return Department.objects.annotate(
        student_count=Count("students")
    ).values("name", "student_count")


def i2():
    """I2 - Retrieve courses in CS."""
    return Course.objects.filter(
        department__code="CS"
    )


def i3():
    """I3 - Find students enrolled in a specific course."""
    return Student.objects.filter(
        enrollments__course__code="CS101"
    ).distinct()


def i4():
    """I4 - Count enrollments per course."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    )


def i5():
    """I5 - Students with no enrollments."""
    return Student.objects.filter(
        enrollments__isnull=True
    )


def i6():
    """I6 - Students with completed enrollments."""
    return Student.objects.filter(
        enrollments__status=Enrollment.Status.COMPLETED
    ).distinct()


def i7():
    """I7 - Departments with no courses."""
    return Department.objects.filter(
        courses__isnull=True
    )


def i8():
    """I8 - Total credit hours per department."""
    return Department.objects.annotate(
        total_credits=Sum("courses__credit_hours")
    ).values("name", "total_credits")

def a1():
    """A1 - Inactive students or students in MATH."""
    return Student.objects.filter(
        Q(is_active=False) |
        Q(department__code="MATH")
    )


def a2():
    """A2 - Active students starting with A, excluding CS."""
    return Student.objects.filter(
        Q(is_active=True) &
        Q(full_name__istartswith="A") &
        ~Q(department__code="CS")
    )


def a3():
    """A3 - Increase CS course credits temporarily."""
    updated = Course.objects.filter(
        department__code="CS"
    ).update(
        credit_hours=F("credit_hours") + 1
    )

    return updated


def a4():
    """A4 - Double course credits."""
    return Course.objects.annotate(
        credits_doubled=F("credit_hours") * 2
    ).order_by("-credits_doubled")


def a5():
    """A5 - Course credit statistics."""
    return Course.objects.aggregate(
        count=Count("id"),
        average=Avg("credit_hours"),
        minimum=Min("credit_hours"),
        maximum=Max("credit_hours")
    )


def a6():
    """A6 - Courses with more than three enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).filter(enrollment_count__gt=3)


def a7():
    """A7 - Top three courses by enrollments."""
    return Course.objects.annotate(
        enrollment_count=Count("enrollments")
    ).order_by("-enrollment_count")[:3]


def a8():
    """A8 - Students and department names."""
    return Student.objects.select_related("department")


def a9():
    """A9 - Students and their enrolled courses."""
    return Student.objects.prefetch_related(
        "enrollments__course"
    )


def a10():
    """A10 - Reverse ForeignKey relationships."""
    department = Department.objects.first()
    course = Course.objects.first()
    student = Student.objects.first()

    return {
        "department_students": department.students.all(),
        "department_courses": department.courses.all(),
        "course_enrollments": course.enrollments.all(),
        "student_enrollments": student.enrollments.all(),
    }


def a11():
    """A11 - Students with two or more non-dropped enrollments."""
    return Student.objects.annotate(
        valid_enrollments=Count(
            "enrollments",
            filter=~Q(enrollments__status=Enrollment.Status.DROPPED)
        )
    ).filter(
        valid_enrollments__gte=2
    )


def a12():
    """A12 - Average course credit hours per department."""
    return Course.objects.values(
        "department__name"
    ).annotate(
        average_credits=Avg("credit_hours")
    )
def count_queries(func):
    with CaptureQueriesContext(connection) as ctx:
        list(func())

    return len(ctx)