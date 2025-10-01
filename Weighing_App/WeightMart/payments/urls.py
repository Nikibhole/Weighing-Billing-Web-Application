from django.urls import path
from .views import payment_process, payment_success, payment_cancel, mock_payment_gateway

app_name = "payments"

urlpatterns = [
    path('checkout/', payment_process, name='payment_process'),
    path('mock-payment/', mock_payment_gateway, name='mock_payment_gateway'),
    path('success/<int:order_id>/', payment_success, name='payment_success'),
    path('cancel/', payment_cancel, name='payment_cancel'),
]
