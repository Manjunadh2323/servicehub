from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.db import transaction

from accounts.models import User
from .models import ProfessionalProfile


class ProfessionalRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "phone",
            "password1",
            "password2",
        ]

    profession = forms.CharField(max_length=100)

    experience_years = forms.IntegerField(
        min_value=0
    )

    visit_charge = forms.DecimalField(
        min_value=0,
        max_digits=10,
        decimal_places=2
    )

    city = forms.CharField(max_length=100)

    description = forms.CharField(
        widget=forms.Textarea,
        required=False
    )

    @transaction.atomic
    def save(self, commit=True):
        user = super().save(commit=False)

        user.role = User.PROFESSIONAL
        user.email = self.cleaned_data["email"]
        user.phone = self.cleaned_data["phone"]

        if commit:
            user.save()

            ProfessionalProfile.objects.create(
                user=user,
                profession=self.cleaned_data["profession"],
                experience_years=self.cleaned_data["experience_years"],
                visit_charge=self.cleaned_data["visit_charge"],
                city=self.cleaned_data["city"],
                description=self.cleaned_data["description"],
            )

        return user
    from .models import ProfessionalProfile


class ProfessionalProfileForm(forms.ModelForm):
    class Meta:
        model = ProfessionalProfile

        fields = [
            "profession",
            "experience_years",
            "visit_charge",
            "city",
            "description",
            "is_available",
        ]

        widgets = {
            "profession": forms.TextInput(
                attrs={
                    "placeholder": "Example: Electrician",
                }
            ),
            "experience_years": forms.NumberInput(
                attrs={
                    "min": "0",
                }
            ),
            "visit_charge": forms.NumberInput(
                attrs={
                    "min": "0",
                    "step": "0.01",
                }
            ),
            "city": forms.TextInput(
                attrs={
                    "placeholder": "Enter your city",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "rows": 5,
                    "placeholder": "Describe your skills and services",
                }
            ),
        }