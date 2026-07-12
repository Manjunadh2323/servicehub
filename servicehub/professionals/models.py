from django.conf import settings
from django.db import models



class ProfessionalProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    profession = models.CharField(max_length=100)

    experience_years = models.PositiveIntegerField(default=0)

    visit_charge = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    city = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    is_available = models.BooleanField(default=True)

    average_rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return self.user.username