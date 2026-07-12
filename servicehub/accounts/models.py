from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    CUSTOMER = "customer"
    PROFESSIONAL = "professional"

    ROLE_CHOICES = [
        (CUSTOMER, "Customer"),
        (PROFESSIONAL, "Professional"),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=CUSTOMER
    )

    phone = models.CharField(
        max_length=15,
        unique=True,
        null=True,
        blank=True
    )

    language = models.CharField(
        max_length=30,
        default="English"
    )

    def __str__(self):
        return self.usernameaz