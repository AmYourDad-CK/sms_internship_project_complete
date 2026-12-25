
from datetime import date

from django.core.management.base import BaseCommand
from departments.models import Department
from students.models import Student
from courses.models import Course, Enrollment


class Command(BaseCommand):
    help = "Create sample SMS departments, students, courses and enrollments"

    def handle(self, *args, **kwargs):

        # ==================================
        # 1. CREATE DEPARTMENTS
        # ==================================

        departments_data = [
            {
                "name": "Business Administration",
                "code": "BBA",
                "description": "Department of Business Administration",
            },
            {
                "name": "Computer Science",
                "code": "CS",
                "description": "Department of Computer Science",
            },
            {
                "name": "Electrical Engineering",
                "code": "EE",
                "description": "Department of Electrical Engineering",
            },
            {
                "name": "Mathematics",
                "code": "MATH",
                "description": "Department of Mathematics",
            },
        ]

        departments = {}

        for item in departments_data:
            department, created = Department.objects.get_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "description": item["description"],
                },
            )

            departments[item["code"]] = department

            self.stdout.write(
                f"Department: {department.name}"
            )

        # ==================================
        # 2. CREATE 20 STUDENTS
        # ==================================

        students_data = [
            ("Aarav Sharma", "BBA001", "BBA", "aarav@example.com"),
            ("Sita Thapa", "BBA002", "BBA", "sita@example.com"),
            ("Rohan Karki", "BBA003", "BBA", "rohan@example.com"),
            ("Anisha Adhikari", "BBA004", "BBA", "anisha@example.com"),
            ("Bikash Gautam", "BBA005", "BBA", "bikash@example.com"),

            ("Chetan KC", "CS001", "CS", "chetan@example.com"),
            ("Nisha Shrestha", "CS002", "CS", "nisha@example.com"),
            ("Suman Bhandari", "CS003", "CS", "suman@example.com"),
            ("Pratik Khadka", "CS004", "CS", "pratik@example.com"),
            ("Aayush Poudel", "CS005", "CS", "aayush@example.com"),

            ("Ramesh BK", "EE001", "EE", "ramesh@example.com"),
            ("Sabina Rana", "EE002", "EE", "sabina@example.com"),
            ("Dipesh Oli", "EE003", "EE", "dipesh@example.com"),
            ("Kritika Basnet", "EE004", "EE", "kritika@example.com"),
            ("Manoj Bohara", "EE005", "EE", "manoj@example.com"),

            ("Anup Joshi", "MATH001", "MATH", "anup@example.com"),
            ("Pooja Bista", "MATH002", "MATH", "pooja@example.com"),
            ("Sagar Rawal", "MATH003", "MATH", "sagar@example.com"),
            ("Ritu Khatri", "MATH004", "MATH", "ritu@example.com"),
            ("Nabin Pandey", "MATH005", "MATH", "nabin@example.com"),
        ]

        students = {}

        inactive_rolls = ["BBA005", "EE005", "MATH005"]

        for full_name, roll, dept_code, email in students_data:

            student, created = Student.objects.get_or_create(
                roll_number=roll,
                defaults={
                    "full_name": full_name,
                    "email": email,
                    "department": departments[dept_code],
                    "date_of_birth": date(2003, 5, 15),
                    "phone": "9800000000",
                    "is_active": roll not in inactive_rolls,
                },
            )

            students[roll] = student

            self.stdout.write(
                f"Student: {student.full_name} - {student.roll_number}"
            )

        # Ensure inactive status is correct even on reruns
        Student.objects.filter(
            roll_number__in=inactive_rolls
        ).update(is_active=False)

        # ==================================
        # 3. CREATE 8 COURSES
        # ==================================

        courses_data = [
            ("Principles of Management", "BBA101", "BBA", 3),
            ("Business Economics", "BBA102", "BBA", 3),

            ("Python Programming", "CS101", "CS", 3),
            ("Database Management System", "CS102", "CS", 4),

            ("Basic Electrical Engineering", "EE101", "EE", 3),
            ("Digital Electronics", "EE102", "EE", 4),

            ("Engineering Mathematics I", "MATH101", "MATH", 3),
            ("Applied Statistics", "MATH102", "MATH", 3),
        ]

        courses = {}

        for title, code, dept_code, credits in courses_data:

            course, created = Course.objects.get_or_create(
                code=code,
                defaults={
                    "title": title,
                    "department": departments[dept_code],
                    "description": f"{title} course",
                    "credit_hours": credits,
                },
            )

            courses[code] = course

            self.stdout.write(
                f"Course: {course.title}"
            )

        # ==================================
        # 4. CREATE 25 ENROLLMENTS
        # ==================================

        enrollment_data = [
            # Business Administration (7)
            ("BBA001", "BBA101", "enrolled"),
            ("BBA001", "BBA102", "completed"),
            ("BBA002", "BBA101", "completed"),
            ("BBA002", "BBA102", "dropped"),
            ("BBA003", "BBA101", "enrolled"),
            ("BBA004", "BBA102", "dropped"),
            ("BBA005", "BBA101", "enrolled"),

            # Computer Science (6)
            ("CS001", "CS101", "completed"),
            ("CS001", "CS102", "enrolled"),
            ("CS002", "CS101", "enrolled"),
            ("CS002", "CS102", "dropped"),
            ("CS003", "CS101", "completed"),
            ("CS004", "CS102", "dropped"),

            # Electrical Engineering (6)
            ("EE001", "EE101", "enrolled"),
            ("EE001", "EE102", "completed"),
            ("EE002", "EE101", "completed"),
            ("EE002", "EE102", "dropped"),
            ("EE003", "EE101", "enrolled"),
            ("EE004", "EE102", "dropped"),

            # Mathematics (6)
            ("MATH001", "MATH101", "completed"),
            ("MATH001", "MATH102", "enrolled"),
            ("MATH002", "MATH101", "enrolled"),
            ("MATH002", "MATH102", "dropped"),
            ("MATH003", "MATH101", "completed"),
            ("MATH004", "MATH102", "dropped"),
        ]

        for roll, course_code, status in enrollment_data:

            enrollment, created = Enrollment.objects.update_or_create(
                student=students[roll],
                course=courses[course_code],
                defaults={
                    "status": status,
                },
            )

            self.stdout.write(
                f"Enrollment: {roll} - {course_code} - {status}"
            )

        # ==================================
        # 5. FINAL SUMMARY
        # ==================================

        self.stdout.write(self.style.SUCCESS(
            "\n====================================\n"
            "SMS SAMPLE DATA CREATED SUCCESSFULLY!\n"
            "===================================="
        ))

        self.stdout.write(
            f"Departments: {Department.objects.count()}"
        )
        self.stdout.write(
            f"Students: {Student.objects.count()}"
        )
        self.stdout.write(
            f"Inactive Students: {Student.objects.filter(is_active=False).count()}"
        )
        self.stdout.write(
            f"Courses: {Course.objects.count()}"
        )
        self.stdout.write(
            f"Enrollments: {Enrollment.objects.count()}"
        )

        for status in ["enrolled", "completed", "dropped"]:
            self.stdout.write(
                f"{status.title()}: "
                f"{Enrollment.objects.filter(status=status).count()}"
            )
