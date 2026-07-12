from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    ProfessionalProfileForm,
    ProfessionalRegistrationForm,
)
from .models import ProfessionalProfile


def professional_register(request):
    if request.method == "POST":
        form = ProfessionalRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()

            ProfessionalProfile.objects.get_or_create(
                user=user,
                defaults={
                    "profession": "Not specified",
                    "city": "Not specified",
                }
            )

            login(request, user)

            messages.success(
                request,
                "Professional account created successfully."
            )

            return redirect("professional_dashboard")

    else:
        form = ProfessionalRegistrationForm()

    return render(
        request,
        "professionals/register.html",
        {
            "form": form
        }
    )


@login_required
def professional_dashboard(request):
    if not hasattr(request.user, "professionalprofile"):
        return redirect("professional_register")

    profile = request.user.professionalprofile

    return render(
        request,
        "professionals/dashboard.html",
        {
            "profile": profile
        }
    )


@login_required
def edit_professional_profile(request):
    profile, created = ProfessionalProfile.objects.get_or_create(
        user=request.user,
        defaults={
            "profession": "Not specified",
            "city": "Not specified",
        }
    )

    if request.method == "POST":
        form = ProfessionalProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Professional profile updated successfully."
            )

            return redirect("professionals:professional_dashboard")

    else:
        form = ProfessionalProfileForm(instance=profile)

    return render(
        request,
        "professionals/edit_profile.html",
        {
            "form": form,
            "profile": profile,
        }
    )


def professional_profile_detail(request, profile_id):
    profile = get_object_or_404(
        ProfessionalProfile,
        id=profile_id
    )

    return render(
        request,
        "professionals/profile_detail.html",
        {
            "profile": profile,
        }
    )
def professional_profile_detail(request, profile_id):
    profile = get_object_or_404(
        ProfessionalProfile,
        id=profile_id
    )

    return render(
        request,
        "professionals/profile_detail.html",
        {
            "profile": profile,
        }
    )