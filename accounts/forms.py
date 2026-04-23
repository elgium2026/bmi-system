from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, BMIRecord


# 🔐 Signup Form
class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = [
            'rank',
            'first_name',
            'middle_initial',
            'last_name',
            'birthdate',
            'username',
            'password1',
            'password2',
        ]


# 🧮 BMI Input Form
class BMIForm(forms.ModelForm):
    class Meta:
        model = BMIRecord
        fields = [
            'sex',
            'weight',
            'height',
            'waist',
            'hip',
            'wrist',
        ]