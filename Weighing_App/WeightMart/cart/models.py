from django.db import models
from django.contrib.auth.models import User
from products.models import Product
from orders.models import Order, OrderItem
from django.shortcuts import render, redirect
from accounts.models import Address
from django.utils.timezone import now

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart of {self.user.username if self.user else 'Unknown'}"


class CartItem(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_on = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f"{self.user.username} - {self.product.name}"

    def total_price(self):
        if self.product.discount_price:
            return self.quantity * self.product.discount_price
        return self.quantity * self.product.price



def checkout(request):
    # Get the pending order of the logged-in user
    order = Order.objects.filter(user=request.user, status='pending').first()
    items = OrderItem.objects.filter(order=order) if order else []

    context = {
        'order': order,
        'items': items,
    }
    return render(request, 'cart/checkout.html', context)

