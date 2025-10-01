from django.contrib import admin
from django.urls import path
from .views import MyView,MyTokenView,RegisterView
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/',RegisterView.as_view()),
    path('login/',MyTokenView.as_view()),
    path('refresh/',TokenRefreshView.as_view()),
    path('me/',MyView.as_view())
]