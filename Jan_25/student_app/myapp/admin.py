from django.contrib import admin
from .models import student, Department
# Register your models here.

# admin.site.register(student)
# admin.site.register(Department)

@admin.register(Department)
class DepartmentSection(admin.ModelAdmin):
    search_fields = ["dname"]

@admin.register(student)
class studentSection(admin.ModelAdmin):
    search_fields = ["sname","department__dname","email"]