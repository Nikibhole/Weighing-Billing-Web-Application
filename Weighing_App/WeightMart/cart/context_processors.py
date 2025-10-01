from cart.models import CartItem
from orders.models import WishlistItem

def cart_and_wishlist_counts(request):
    cart_count = 0
    wishlist_count = 0
    if request.user.is_authenticated:
        cart_count = CartItem.objects.filter(user=request.user).count()
        wishlist_count = WishlistItem.objects.filter(user=request.user).count()
    return {
        'cart_count': cart_count,
        'wishlist_count': wishlist_count
    }
