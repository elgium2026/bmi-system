import json
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import BMIRecord
from .forms import SignUpForm


# =========================
# LOGIN
# =========================
def login_view(request):
    if request.user.is_authenticated:
        return redirect('bmi')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('bmi')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'login.html')


# =========================
# LOGOUT
# =========================
def logout_view(request):
    logout(request)
    return redirect('login')


# =========================
# SIGNUP
# =========================
def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully. Please login.')
            return redirect('login')
    else:
        form = SignUpForm()

    return render(request, 'signup.html', {'form': form})


# =========================
# BMI COMPUTE
# =========================
@login_required
def bmi_view(request):
    if request.method == 'POST':
        weight = float(request.POST.get('weight'))
        height_cm = float(request.POST.get('height'))

        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        bmi = round(bmi, 1)

        # WHO classification
        if bmi < 18.5:
            who = "UNDERWEIGHT"
        elif bmi < 25:
            who = "NORMAL"
        elif bmi < 30:
            who = "OVERWEIGHT"
        else:
            who = "OBESE"

        # PNP classification (example same as WHO for now)
        pnp = who

        # Max acceptable BMI (simplified = 25)
        max_bmi = 25

        max_normal_weight = round((height_m ** 2) * max_bmi, 1)
        weight_to_lose = round(weight - max_normal_weight, 1)

        # Save to DB
        BMIRecord.objects.create(
            user=request.user,
            bmi=bmi,
            who_classification=who,
            pnp_classification=pnp,
            weight_to_lose=weight_to_lose,
            max_normal_weight=max_normal_weight
        )

        context = {
            'bmi': bmi,
            'who': who,
            'pnp': pnp,
            'weight_to_lose': weight_to_lose,
            'max_normal_weight': max_normal_weight
        }

        return render(request, 'bmi_result.html', context)

    return render(request, 'bmi_form.html')


# =========================
# BMI HISTORY
# =========================
@login_required
def bmi_history(request):
    records = BMIRecord.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'bmi_history.html', {'records': records})


# =========================
# BMI CHART
# =========================
@login_required
def bmi_chart(request):
    records = BMIRecord.objects.filter(user=request.user).order_by('created_at')

    dates = [r.created_at.strftime("%Y-%m-%d %H:%M") for r in records]
    bmis = [r.bmi for r in records]

    context = {
        'dates': json.dumps(dates),
        'bmis': json.dumps(bmis)
    }

    return render(request, 'bmi_chart.html', context)