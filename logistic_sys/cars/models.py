from django.db import models


# Create your models here.
class Car(models.Model):
    number = models.CharField(max_length=9, null=False, blank=False)
    brand = models.CharField(max_length=20, null=False, blank=False)
    model = models.CharField(max_length=20, null=False, blank=False)
    vin_code = models.CharField(max_length=17, null=False, blank=False)
    year = models.IntegerField(max_length=4, null=False, blank=False)
    current_mileage = models.IntegerField(max_length=7, null=False)
    cargo_param_length = models.DecimalField(max_digits=4, decimal_places=2, null=False, blank=False)
    cargo_param_width = models.DecimalField(max_digits=3, decimal_places=2, null=False, blank=False)
    cargo_param_height = models.DecimalField(max_digits=3, decimal_places=2, null=False, blank=False)
    next_service_mileage = models.IntegerField(max_length=7, null=False)

