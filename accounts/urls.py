from django.contrib import admin
from django.urls import path, include
from accounts import views

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),

    # 👉 Homepage → Login page
    path('', views.login_view, name='home'),

    # 👉 Include all app URLs (login, signup, bmi, history, etc.)
    path('', include('accounts.urls')),
]