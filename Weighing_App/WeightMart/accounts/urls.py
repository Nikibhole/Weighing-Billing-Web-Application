from django.urls import path
from .views import register, login_view, logout_view, contact, about, profile_view, add_address, edit_profile, \
    change_password, edit_address, delete_address

app_name = "accounts"

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('contact/', contact, name='contact'),
    path('about/', about, name='about'),
    path('profile/', profile_view, name='profile-page'),
    path('profile/edit/', edit_profile, name='edit-profile'),
    path('profile/add-address/', add_address, name='add-address'),
    path('profile/change-password/', change_password, name='change-password'),
    path('profile/edit-address/<int:address_id>/', edit_address, name='edit-address'),
    path('profile/delete-address/<int:address_id>/', delete_address, name='delete-address'),
    path('contact/', contact, name='contact'),
]
