from django.urls import path
from .views import *

app_name = "orders"

urlpatterns = [
    path('', order_list, name='order_list'),
    path('<int:pk>/', order_detail, name='order_detail'),
    path('create/', create_order, name='create_order'),
    path('wishlist/', wishlist_page, name='wishlist'),
    path('wishlist/add/<int:product_id>/', add_to_wishlist, name='add_to_wishlist'),
    path('wishlist/remove/<int:product_id>/', remove_from_wishlist, name='remove_from_wishlist'),
    path('wishlist/move-to-cart/<int:product_id>/', move_to_cart, name='move_to_cart'),
    path('update-status/<int:pk>/<str:status>/', update_order_status, name='update_order_status'),
    path('admin-dashboard/', admin_dashboard, name='admin_dashboard'),
    path("confirmation/<int:order_id>/", order_confirmation, name="order_confirmation"),

]
