from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required

from .forms import CustomerRegistrationForm


def customer_register(request):
    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully.")
            return redirect("home")
    else:
        form = CustomerRegistrationForm()

    return render(
        request,
        "accounts/customer_register.html",
        {"form": form}
    )


def user_login(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Login successful.")
            return redirect("home")
    else:
        form = AuthenticationForm()

    return render(
        request,
        "accounts/login.html",
        {"form": form}
    )


def user_logout(request):
    logout(request)
    messages.success(request, "You have logged out.")
    return redirect("home")
@login_required
def customer_dashboard(request):
    bookings = request.user.bookings.all().order_by("-created_at")

    return render(
        request,
        "accounts/customer_dashboard.html",
        {
            "bookings": bookings
        }
    )