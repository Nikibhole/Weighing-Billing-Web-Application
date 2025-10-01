from django.db import models

# Create your models here.

class Emp(models.Model):
    e_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    mobile = models.BigIntegerField()
    city = models.CharField(max_length=30)

