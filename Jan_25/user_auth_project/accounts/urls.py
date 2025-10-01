from django.contrib import admin
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import *
urlpatterns = [
    path("", home, name='home'),
    path("register/", register, name='register'),
    path("login/", custom_login, name='login'),
    path("logout/", custom_logout, name='logout'),
    path("submit_register/", submit_register, name="submit_register"),
    path("delete_user/<int:id>", deleteUser, name="delete_user"),
    path("edit_user/<int:id>", editUser, name="edit_user"),
    path("verify-otp/", verifyotp, name="verify-otp"),
    path("contact-us/", contactus, name="contact-us"),
    path("resend-otp/", resendotp, name="resend-otp"),
]