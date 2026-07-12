from django.db import models


class Service(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    minimum_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    maximum_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return self.name