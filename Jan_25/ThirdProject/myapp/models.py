from django.db import models

class student(models.Model):
    roll_no = models.IntegerField(unique=True)
    sname = models.CharField(max_length=50)
    email = models.EmailField()
    mobile = models.BigIntegerField(unique=True)
    city = models.CharField(max_length=20)
    age = models.IntegerField(default=18)
    doj = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.sname
