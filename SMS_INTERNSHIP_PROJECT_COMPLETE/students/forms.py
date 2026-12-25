
from datetime import date

from django import forms

from departments.models import Department
from .models import Student


INPUT = (
    "block w-full rounded-lg border border-slate-300 "
    "bg-white px-3 py-2 text-sm "
    "focus:border-indigo-500 focus:outline-none"
)

FILE_INPUT = (
    "block w-full rounded-lg border border-slate-300 "
    "p-2 text-sm"
)

CHECKBOX = "h-4 w-4 rounded"


class StudentSearchForm(forms.Form):

    q = forms.CharField(
        required=False,
        label="Search students",
        widget=forms.TextInput(
            attrs={
                "class": INPUT,
                "placeholder": "Name, email or roll number"
            }
        )
    )

    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        required=False,
        empty_label="All departments",
        widget=forms.Select(attrs={"class": INPUT})
    )


class StudentForm(forms.ModelForm):

    class Meta:

        model = Student

        fields = [
            "full_name",
            "email",
            "roll_number",
            "department",
            "date_of_birth",
            "phone",
            "profile_image",
            "is_active",
        ]

        widgets = {
            "full_name": forms.TextInput(
                attrs={"class": INPUT}
            ),

            "email": forms.EmailInput(
                attrs={"class": INPUT}
            ),

            "roll_number": forms.TextInput(
                attrs={"class": INPUT}
            ),

            "department": forms.Select(
                attrs={"class": INPUT}
            ),

            "date_of_birth": forms.DateInput(
                attrs={
                    "type": "date",
                    "class": INPUT
                },
                format="%Y-%m-%d"
            ),

            "phone": forms.TextInput(
                attrs={"class": INPUT}
            ),

            "profile_image": forms.FileInput(
                attrs={
                    "class": FILE_INPUT,
                    "accept": "image/*"
                }
            ),

            "is_active": forms.CheckboxInput(
                attrs={"class": CHECKBOX}
            ),
        }

    def clean_email(self):

        email = self.cleaned_data["email"].lower()

        return email

    def clean_date_of_birth(self):

        dob = self.cleaned_data["date_of_birth"]

        if dob >= date.today():

            raise forms.ValidationError(
                "Date of birth must be in the past."
            )

        return dob

    def clean_phone(self):

        phone = self.cleaned_data["phone"].strip()

        if phone and not phone.lstrip("+").isdigit():

            raise forms.ValidationError(
                "Use digits only, with an optional leading +."
            )

        return phone
