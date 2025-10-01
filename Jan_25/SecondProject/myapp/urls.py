
from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [

    path("home/", home, name="home"),
    path("about/", about, name="about"),
    path("products/", products, name="products"),
    path("contact/", contact, name="contact"),

]