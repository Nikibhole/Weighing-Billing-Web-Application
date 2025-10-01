from django.db import models
from django.db.models import CharField


# Create your models here.

class Department(models.Model):
    dname = models.CharField(max_length=20)

    def __str__(self):
        return self.dname


class student(models.Model):
    roll_no = models.IntegerField()
    sname = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    mobile = models.BigIntegerField(unique=True)
    city = models.CharField(max_length=30)
    doj = models.DateField(auto_now_add=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.sname



