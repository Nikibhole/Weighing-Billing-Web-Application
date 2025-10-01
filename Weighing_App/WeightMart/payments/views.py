from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from cart.models import CartItem
from orders.models import Order, OrderItem
from payments.models import Payment

@login_required
def payment_process(request):
    items = CartItem.objects.filter(user=request.user)
    if not items.exists():
        return redirect('cart:cart_detail')

    total = sum(it.total_price() for it in items)

    if request.method == 'POST':
        method = request.POST.get('method')
        order = Order.objects.create(user=request.user, total_amount=total, status='pending')

        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.total_price()
            )

        if method == 'cash':
            Payment.objects.create(user=request.user, order=order, method=method, paid=True)
            order.status = 'completed'
            order.save()
            items.delete()
            return redirect('payments:payment_success', order_id=order.id)

        request.session['mock_order_id'] = order.id
        request.session['mock_payment_method'] = method
        return redirect('payments:mock_payment_gateway')

    return render(request, 'payments/checkout.html', {'items': items, 'total': total})

@login_required
def mock_payment_gateway(request):
    order_id = request.session.get('mock_order_id')
    method = request.session.get('mock_payment_method')
    if not order_id or not method:
        return redirect('cart:cart_detail')

    order = get_object_or_404(Order, id=order_id, user=request.user)

    if request.method == 'POST':
        outcome = request.POST.get('outcome')
        if outcome == 'success':
            Payment.objects.create(user=request.user, order=order, method=method, paid=True)
            order.status = 'completed'
            order.save()
            CartItem.objects.filter(user=request.user).delete()
            return redirect('payments:payment_success', order_id=order.id)
        else:
            order.delete()
            return redirect('payments:payment_cancel')

    return render(request, 'payments/mock_payment.html', {'order': order, 'method': method})

@login_required
def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'payments/success.html', {'order': order})

@login_required
def payment_cancel(request):
    return render(request, 'payments/cancel.html')
