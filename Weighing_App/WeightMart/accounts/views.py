from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Profile, Address
from django.contrib.auth import update_session_auth_hash
from orders.models import Order

def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirm_password = request.POST["confirm_password"]

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return render(request, "accounts/register.html")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return render(request, "accounts/register.html")

        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect("accounts:login")

    return render(request, "accounts/register.html")


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f"Welcome, {user.username}!")
            return redirect('products:product_list')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('accounts:login')

    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    return render(request, "accounts/logout.html")


@login_required
def add_address(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        phone = request.POST.get("phone")
        address_line = request.POST.get("address_line")
        city = request.POST.get("city")
        state = request.POST.get("state")
        zip_code = request.POST.get("postal_code")
        country = request.POST.get("country")


        if not (full_name and phone and address_line and city and state and zip_code and country):
            messages.error(request, "Please fill all fields")
            return render(request, "accounts/add_address.html")


        Address.objects.create(
            user=request.user,
            full_name=full_name,
            phone=phone,
            address_line=address_line,
            city=city,
            state=state,
            zip_code=zip_code,
            country=country
        )

        messages.success(request, "Address added successfully")
        return redirect('accounts:profile-page')  # redirect to profile


    return render(request, "accounts/add_address.html")


@login_required
def edit_address(request, address_id):
    address = Address.objects.get(id=address_id, user=request.user)
    if request.method == "POST":
        address.full_name = request.POST.get("full_name")
        address.phone = request.POST.get("phone")
        address.address_line = request.POST.get("address_line")
        address.city = request.POST.get("city")
        address.state = request.POST.get("state")
        address.zip_code = request.POST.get("postal_code")
        address.country = request.POST.get("country")
        address.save()
        messages.success(request, "Address updated successfully")
        return redirect('accounts:profile-page')
    return render(request, "accounts/edit_address.html", {"address": address})

@login_required
def delete_address(request, address_id):
    address = Address.objects.get(id=address_id, user=request.user)
    address.delete()
    messages.success(request, "Address deleted successfully")
    return redirect('accounts:profile-page')




def contact(request):
    return render(request, 'contact.html')


def about(request):
    return render(request, 'about.html')


@login_required
def profile_view(request):
    addresses = Address.objects.filter(user=request.user)
    orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    return render(request, 'accounts/profile.html', {
        "addresses": addresses,
        "orders": orders,
    })

@login_required
def edit_profile(request):
    user = request.user
    if request.method == "POST":
        user.first_name = request.POST.get("first_name")
        user.last_name = request.POST.get("last_name")
        user.email = request.POST.get("email")
        user.save()
        messages.success(request, "Profile updated successfully")
        return redirect('accounts:profile-page')
    return render(request, "accounts/edit_profile.html", {"user": user})


@login_required
def change_password(request):
    user = request.user

    if request.method == "POST":
        current = request.POST.get("current_password")
        new = request.POST.get("new_password")
        confirm = request.POST.get("confirm_password")

        if not user.check_password(current):
            messages.error(request, "Current password is incorrect")
            return redirect('accounts:change-password')

        if new != confirm:
            messages.error(request, "New passwords do not match")
            return redirect('accounts:change-password')


        user.set_password(new)
        user.save()
        update_session_auth_hash(request, user) 
        messages.success(request, "Password changed successfully")
        return redirect('accounts:profile-page')

    return render(request, "accounts/change_password.html")

def contact(request):
    return render(request, 'accounts/contact.html')




