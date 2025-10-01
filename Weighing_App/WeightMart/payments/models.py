from django.db import models
from django.contrib.auth.models import User
from orders.models import Order
from datetime import datetime

class Payment(models.Model):
    PAYMENT_METHODS = (
        ('cash', 'Cash'),
        ('gpay', 'GPay / UPI'),
        ('card', 'Card'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    method = models.CharField(max_length=20, choices=PAYMENT_METHODS)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=datetime.now)

    def __str__(self):
        return f"{self.user.username} - {self.method} - {'Paid' if self.paid else 'Pending'}"
