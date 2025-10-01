from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICE=(("ADMIN","admin"),("USER","user"))
    role=models.CharField(max_length=60,choices=ROLE_CHOICE,default='USER')

