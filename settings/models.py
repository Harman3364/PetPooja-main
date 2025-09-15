from django.db import models

# Create your models here.


class MeasurementCategory(models.Model):
    """
    Category of measurement, e.g., Weight, Volume, Length, Temperature, etc.
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class MeasurementType(models.Model):
    """
    Specific measurement unit under a category, e.g., Gram, Kilogram under Weight
    """
    category = models.ForeignKey(MeasurementCategory, on_delete=models.CASCADE, related_name="measurement_types")
    name = models.CharField(max_length=100)   # e.g., Gram, Liter, Cup
    unit = models.CharField(max_length=20)    # e.g., g, kg, ml, l, cup

    def __str__(self):
        return f"{self.name} ({self.unit})"
