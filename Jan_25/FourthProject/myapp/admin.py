from django.contrib import admin
from .models import Student
from .views import register

# Register your models here.
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll_no', 'course', 'email', 'phone', 'dob', 'gender', 'address')
    list_filter = ('roll_no', 'course','gender')