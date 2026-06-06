from django.contrib import admin
from.models import BMI

@admin.register(BMI)
class BMIAdmin(admin.ModelAdmin):
    list_display = ['name', 'height', 'weight', 'bmi', 'category', 'created_at']
    list_filter = ['category']
    search_fields = ['name']

# Register your models here.
