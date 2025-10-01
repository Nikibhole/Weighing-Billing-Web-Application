from django.db import models
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.user.username


class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    full_name = models.CharField(max_length=100, default='unknown')
    phone = models.CharField(max_length=15, default='0000000000')
    address_line = models.TextField(default='N/A')
    city = models.CharField(max_length=50, default='N/A')
    state = models.CharField(max_length=50, default='N/A')
    zip_code = models.CharField(max_length=10, default='000000')
    country = models.CharField(max_length=100, default='India')
    default = models.BooleanField(default=False)


    def __str__(self):
        return f"{self.full_name}, {self.city}"

class RegisterForm(UserCreationForm):
        email = forms.EmailField(required=True)

        class Meta:
            model = User
            fields = ['username', 'email', 'password1', 'password2']

class LoginForm(AuthenticationForm):
        username = forms.CharField(max_length=150)
        password = forms.CharField(widget=forms.PasswordInput)

