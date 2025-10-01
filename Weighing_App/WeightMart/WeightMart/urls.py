from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render
from django.conf.urls.static import static
from django.conf import settings
from products.models import Product



def home(request):
    featured_products = Product.objects.filter(is_featured=True)[:8]
    all_products = Product.objects.all()
    return render(request, 'index.html', {
        'featured_products': featured_products,
        'all_products': all_products,
    })


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
    path('cart/', include(('cart.urls', 'cart'), namespace='cart')),
    path('orders/', include(('orders.urls', 'orders'), namespace='orders')),
    path('payments/', include('payments.urls', namespace='payments')),
    path('products/', include(('products.urls', 'products'), namespace='products')),
    path('services/', include(('services.urls', 'services'), namespace='services')),

]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
