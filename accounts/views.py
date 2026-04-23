from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from datetime import date
import json

from django.db.models import Avg
from .forms import CustomUserCreationForm, BMIForm
from .models import BMIRecord


# 🏠 Home
def home(request):
    return HttpResponse("BMI System is working")


# 🔐 CUSTOM LOGIN (SINGLE LOGIN FOR USER + ADMIN)
def custom_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔥 ROLE-BASED REDIRECT
            if user.is_staff:
                return redirect('/admin/')
            else:
                return redirect('/bmi/')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


# 🚪 LOGOUT
def custom_logout(request):
    logout(request)
    return redirect('/login/')


# 📝 Signup
def signup(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/login/')
    else:
        form = CustomUserCreationForm()

    return render(request, 'signup.html', {'form': form})


# 🔢 Age
def calculate_age(birthdate):
    if not birthdate:
        return 0
    today = date.today()
    return today.year - birthdate.year - (
        (today.month, today.day) < (birthdate.month, birthdate.day)
    )


# 📊 Max BMI by age
def get_max_bmi(age):
    if age < 30:
        return 24.9
    elif age <= 34:
        return 25
    elif age <= 39:
        return 25.5
    elif age <= 44:
        return 26
    elif age <= 50:
        return 26.5
    return 27


# 🌍 WHO
def who_class(bmi):
    if bmi < 18.5:
        return "UNDERWEIGHT"
    elif bmi < 25:
        return "NORMAL"
    elif bmi < 30:
        return "OVERWEIGHT"
    elif bmi < 35:
        return "OBESE CLASS 1"
    elif bmi < 40:
        return "OBESE CLASS 2"
    return "OBESE CLASS 3"


# 🇵🇭 PNP
def pnp_class(bmi):
    if bmi <= 18.5:
        return "UNDERWEIGHT"
    elif bmi <= 24.9:
        return "NORMAL"
    elif bmi <= 26:
        return "ACCEPTABLE BMI"
    elif bmi <= 29.9:
        return "OVERWEIGHT"
    elif bmi <= 34.9:
        return "OBESE CLASS 1"
    elif bmi <= 39.9:
        return "OBESE CLASS 2"
    return "OBESE CLASS 3"


# 🧮 BMI FORM
@login_required
def bmi_form(request):
    if request.method == 'POST':
        form = BMIForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.user = request.user

            bmi = record.weight / ((record.height / 100) ** 2)
            record.bmi = round(bmi, 1)

            age = calculate_age(request.user.birthdate)

            record.who_classification = who_class(bmi)
            record.pnp_classification = pnp_class(bmi)

            max_bmi = get_max_bmi(age)
            target = ((record.height / 100) ** 2) * max_bmi

            record.max_normal_weight = round(target, 1)
            record.weight_to_lose = round(record.weight - target, 1)

            record.save()

            return render(request, 'bmi_result.html', {'record': record})
    else:
        form = BMIForm()

    return render(request, 'bmi_form.html', {
        'form': form,
        'age': calculate_age(request.user.birthdate)
    })


# 📜 HISTORY
@login_required
def bmi_history(request):
    records = BMIRecord.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'bmi_history.html', {'records': records})


# 📊 CHART
@login_required
def bmi_chart(request):
    records = BMIRecord.objects.filter(user=request.user).order_by('created_at')

    context = {
        'dates': json.dumps([r.created_at.strftime("%Y-%m-%d") for r in records]),
        'bmis': json.dumps([r.bmi for r in records]),
    }

    return render(request, 'bmi_chart.html', context)


# 📈 ADMIN DASHBOARD
@staff_member_required
def dashboard(request):
    total_users = BMIRecord.objects.values('user').distinct().count()
    avg_bmi = BMIRecord.objects.aggregate(avg=Avg('bmi'))['avg']

    overweight = BMIRecord.objects.filter(bmi__gte=25).count()
    obese = BMIRecord.objects.filter(bmi__gte=30).count()

    return render(request, 'dashboard.html', {
        'total_users': total_users,
        'avg_bmi': round(avg_bmi, 1) if avg_bmi else 0,
        'overweight': overweight,
        'obese': obese,
    })