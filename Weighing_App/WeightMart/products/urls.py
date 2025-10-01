from django.urls import path
from .views import *

app_name = 'products'

urlpatterns = [
    path('', product_list, name='product_list'),
    path('<int:pk>/', product_detail, name='product_detail'),
    path('add_product/', add_product, name='add_product'),
]
