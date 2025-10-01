from django.contrib import admin
from .models import Student
# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'course', 'mobile', 'gender', 'dob', 'image')
    search_fields = ('email','mobile')
    list_filter = ('course','gender')
    list_per_page = 10