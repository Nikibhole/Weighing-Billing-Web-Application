import os

from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from datetime import timedelta, timezone
from django.utils import timezone
from django.forms import CharField


# Create your models here.


class TempUser(models.Model):
    email = models.EmailField()
    username = models.CharField(max_length=30)
    password = models.CharField(max_length=400)
    otp = models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)


    def is_otp_expired(self):
        return timezone.now() > self.created_at + timedelta(minutes=1)

class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

class Student(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    dob = models.DateField()
    gender =  models.CharField(max_length=10)
    course = models.CharField(max_length=15)
    mobile = models.BigIntegerField()
    address = models.TextField()
    image = models.ImageField(upload_to='uploads/', null=True, blank=True)

    def __str__(self):
        return self.full_name


    def save(self, *args, **kwargs):
        try:
            old_instance = Student.objects.get(pk=self.pk)
            if old_instance.image != self.image:
                if old_instance.image and os.path.isfile(old_instance.image.path):
                    os.remove(old_instance.image.path)
        except Student.DoesNotExist:
            pass

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.image:
            if self.path.isfile(self.image.path):
                os.remove(self.image.path)
            super().delete(*args, **kwargs)


