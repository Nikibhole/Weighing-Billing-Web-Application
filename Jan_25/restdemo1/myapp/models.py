from django.db import models

# Create your models here.

class Student(models.Model):
    roll_no = models.IntegerField()
    s_name = models.CharField(max_length=20)
    city = models.CharField(max_length=20)

    def __str__(self):
        return self.s_name
