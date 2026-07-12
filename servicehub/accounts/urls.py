from django.urls import path
from . import views

urlpatterns = [
    path(
        "register/",
        views.customer_register,
        name="customer_register"
    ),

    path(
        "login/",
        views.user_login,
        name="login"
    ),

    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),

    path(
        "dashboard/",
        views.customer_dashboard,
        name="customer_dashboard"
    ),
]
