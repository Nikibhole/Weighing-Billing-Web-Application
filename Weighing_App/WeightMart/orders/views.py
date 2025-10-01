from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse
from .models import WishlistItem
from products.models import Product
from cart.models import CartItem
from django.contrib.auth.decorators import user_passes_test
from django.core.mail import send_mail
from django.conf import settings
from .models import Order,OrderItem
from django.contrib import messages
from django.db.models import Sum, F, ExpressionWrapper, DecimalField
from django.utils.timezone import now

@login_required
def wishlist_page(request):
    items = WishlistItem.objects.filter(user=request.user).select_related('product')
    return render(request, 'wishlist/wishlist.html', {'items': items})


@login_required
def add_to_wishlist(request, product_id):

    product = get_object_or_404(Product, id=product_id)
    WishlistItem.objects.get_or_create(user=request.user, product=product)


    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse({'ok': True, 'message': 'Added to wishlist'})

    return redirect('orders:wishlist')



@login_required
def remove_from_wishlist(request, product_id):
    WishlistItem.objects.filter(user=request.user, product_id=product_id).delete()

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        return JsonResponse({'ok': True, 'message': 'Removed from wishlist'})

    return redirect('orders:wishlist')



@login_required
def move_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    ci, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': 1}
    )
    if not created:
        ci.quantity += 1
        ci.save()
    WishlistItem.objects.filter(user=request.user, product=product).delete()
    return redirect('cart:cart_detail')




@login_required
def order_list(request):


    if request.user.is_staff:  # Admin user
        orders = Order.objects.all().order_by('-created_at')
    else:
        orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})


@login_required
def order_detail(request, pk):

    order = get_object_or_404(Order, pk=pk)
    if request.user != order.user and not request.user.is_staff:
        return redirect('home')
    for item in order.items.all():
        item.subtotal_value = item.subtotal()
    return render(request, 'orders/order_detail.html', {'order': order})



@login_required
def create_order(request):
    """
    Redirects to checkout page. Actual order creation handled in cart/checkout flow.
    """
    return redirect('cart:checkout')


@user_passes_test(lambda u: u.is_staff)  # Only admin/staff
def update_order_status(request, pk, status):
    order = get_object_or_404(Order, pk=pk)
    previous_status = order.status
    order.status = status
    order.save()

    # Send email to customer
    subject = f"Your Order #{order.id} Status Update"
    message = f"""
Hello {order.user.first_name or order.user.username},

Your order #{order.id} has been updated.

Previous Status: {previous_status.capitalize()}
Current Status: {order.get_status_display()}

You can track your order using your account: {request.build_absolute_uri('/orders/')}

Thank you for shopping with WeightMart!
    
Best regards,
WeightMart Team
"""
    recipient = [order.user.email]
    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            recipient,
            fail_silently=False,
        )
        messages.success(
            request,
            f"Order #{order.id} marked as '{status}'. Email sent to {order.user.username} ({order.user.email})."
        )
    except Exception as e:
        messages.error(
            request,
            f"Order #{order.id} marked as '{status}', but failed to send email: {str(e)}"
        )

    return redirect('orders:order_list')



@staff_member_required
def admin_dashboard(request):
    """
    Admin dashboard showing revenue, profit, daily sales, and top products for the current month.
    """
    # Current month and year
    current_month = now().month
    current_year = now().year

    # Orders for this month
    orders = Order.objects.filter(created_at__year=current_year, created_at__month=current_month)

    # Total revenue
    total_revenue = orders.aggregate(total=Sum('total_amount'))['total'] or 0

    # Total profit (requires cost_price in Product)
    try:
        total_profit = OrderItem.objects.filter(
            order__created_at__year=current_year,
            order__created_at__month=current_month
        ).aggregate(
            profit=Sum(
                ExpressionWrapper(F('price') - F('product__cost_price'), output_field=DecimalField())
            )
        )['profit'] or 0
    except Exception:
        total_profit = "N/A"  # in case cost_price does not exist

    # Daily sales for chart (date and total revenue)
    daily_sales = orders.extra({'day': "date(created_at)"}).values('day').annotate(total=Sum('total_amount')).order_by('day')

    # Top 5 selling products
    top_products = OrderItem.objects.filter(
        order__created_at__year=current_year,
        order__created_at__month=current_month
    ).values('product__name').annotate(quantity_sold=Sum('quantity')).order_by('-quantity_sold')[:5]

    context = {
        'total_revenue': total_revenue,
        'total_profit': total_profit,
        'daily_sales': daily_sales,
        'top_products': top_products,
    }

    return render(request, 'orders/admin_dashboard.html', context)


def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, "orders/order_confirmation.html", {"order": order})