from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import CartItem
from products.models import Product
from orders.models import Order, OrderItem

# Display all cart items
@login_required
def cart_detail(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(it.total_price() for it in items)
    return render(request, 'cart/cart.html', {'items': items, 'total': total})

# Add product to cart
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    quantity = int(request.GET.get('quantity', 1))
    ci, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': quantity}
    )
    if not created:
        ci.quantity += quantity
        ci.save()
    return redirect('cart:cart_detail')

# Remove product from cart
@login_required
def remove_from_cart(request, item_id):
    CartItem.objects.filter(id=item_id, user=request.user).delete()
    return redirect('cart:cart_detail')

# Checkout page
@login_required
def checkout(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    if not items.exists():
        return redirect('products:product_list')  # redirect if cart empty
    total = sum(it.total_price() for it in items)
    return render(request, 'cart/checkout.html', {'items': items, 'total': total})

@login_required
def place_order(request):
    if request.method == 'POST':
        items = CartItem.objects.filter(user=request.user).select_related('product')
        if not items.exists():
            return redirect('cart:cart_detail')

        address = request.POST.get('address', 'No address provided')
        payment_method = request.POST.get('payment_method', 'cash')

        order = Order.objects.create(
            user=request.user,
            address=address,
            total_amount=0,  # will calculate below
            status='pending'
        )

        total = 0
        for it in items:
            # Use the price per item from CartItem (discounted if applicable)
            price_per_item = it.total_price() / it.quantity
            OrderItem.objects.create(
                order=order,
                product=it.product,
                product_name=it.product.name,
                price=price_per_item,
                quantity=it.quantity
            )
            total += it.total_price()

        order.total_amount = total
        order.save()

        # Clear the cart
        items.delete()

        # Redirect to confirmation page
        return redirect('orders:order_confirmation', order_id=order.id)

    return redirect('cart:checkout')
