from django.urls import path
from . import views

app_name = "professionals"

urlpatterns = [
    path(
        "register/",
        views.professional_register,
        name="professional_register"
    ),
    path(
        "dashboard/",
        views.professional_dashboard,
        name="professional_dashboard"
    ),
    path(
        "profile/edit/",
        views.edit_professional_profile,
        name="edit_profile"
    ),
        path(
        "profile/<int:profile_id>/",
        views.professional_profile_detail,
        name="profile_detail"
    ),
]