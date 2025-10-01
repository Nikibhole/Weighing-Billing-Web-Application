from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=20)
    roll_no = models.IntegerField()
    course = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    phone = models.BigIntegerField()
    dob = models.DateField()
    gender = models.CharField(max_length=10)
    address = models.TextField()

    def __str__(self):
        return self.name


