from django.urls import path
from .views import *

app_name = "services"

urlpatterns = [
    path("", service_list, name="service_list"),
    path("<int:pk>/", service_detail, name="service_detail"),

    path('calibration/', calibration, name='calibration'),
    path('repair/', repair, name='repair'),
    path('consultation/', consultation, name='consultation'),
    path('delivery/', delivery, name='delivery'),
    path('warranty/', warranty, name='warranty'),
    path('training/', training, name='training'),
]

