from django.contrib import admin
from .models import CustomUser, BMIRecord


# 👤 CUSTOM USER ADMIN
@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = (
        'username',
        'rank',
        'first_name',
        'last_name',
        'birthdate'
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'rank'
    )


# 🧮 BMI RECORD ADMIN (ENHANCED)
@admin.register(BMIRecord)
class BMIRecordAdmin(admin.ModelAdmin):

    # 🔹 DISPLAY COLUMNS
    list_display = (
        'username',
        'full_name',
        'rank',
        'bmi',
        'who_classification',
        'pnp_classification',
        'weight_to_lose',
        'max_normal_weight',
        'created_at'
    )

    # 🔹 FILTERS (RIGHT SIDE)
    list_filter = (
        'created_at',
        'who_classification',
        'pnp_classification',
        'user__rank'
    )

    # 🔹 SEARCH BAR
    search_fields = (
        'user__username',
        'user__first_name',
        'user__last_name',
        'user__rank'
    )

    # 🔹 SORT (LATEST FIRST)
    ordering = ('-created_at',)

    # 🔹 CUSTOM COLUMNS
    def username(self, obj):
        return obj.user.username

    def full_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"

    def rank(self, obj):
        return obj.user.rank

    # 🔹 COLUMN LABELS
    username.short_description = "Username"
    full_name.short_description = "Full Name"
    rank.short_description = "Rank"