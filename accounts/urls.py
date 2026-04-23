from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Auth
    path('login/', views.custom_login, name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('signup/', views.signup, name='signup'),

    # BMI
    path('bmi/', views.bmi_form, name='bmi_form'),
    path('history/', views.bmi_history, name='bmi_history'),
    path('chart/', views.bmi_chart, name='bmi_chart'),

    # Admin dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
]