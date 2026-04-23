from django.contrib.auth.models import AbstractUser
from django.db import models


# 👤 CUSTOM USER MODEL
class CustomUser(AbstractUser):
    rank = models.CharField(max_length=50)
    middle_initial = models.CharField(max_length=5, blank=True)
    birthdate = models.DateField(null=True, blank=True)  # ✅ FIXED (optional)

    def __str__(self):
        return f"{self.rank} {self.first_name} {self.last_name}"


# 🧮 BMI RECORD MODEL
class BMIRecord(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)

    sex = models.CharField(max_length=10)

    weight = models.FloatField()   # kg
    height = models.FloatField()   # cm

    waist = models.FloatField()
    hip = models.FloatField()
    wrist = models.FloatField()

    bmi = models.FloatField(null=True, blank=True)

    who_classification = models.CharField(max_length=50, blank=True)
    pnp_classification = models.CharField(max_length=50, blank=True)

    weight_to_lose = models.FloatField(null=True, blank=True)
    max_normal_weight = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - BMI: {self.bmi}"