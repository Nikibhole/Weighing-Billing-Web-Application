from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [

    path('show-data/', show_data, name="show-data"),
]