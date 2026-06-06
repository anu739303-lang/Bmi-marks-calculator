from django.contrib import admin

from .models import Student
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'roll_number', 'maths', 'science', 'english', 'total', 'percentage', 'grade']
    list_filter = ['grade']
    search_fields = ['name', 'roll_number']
    ordering = ['-created_at']

# Register your models here.
