import random
from django.utils import timezone


from enum import unique
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.shortcuts import render, redirect
from django.template.loader_tags import do_block
from django.views.decorators.cache import never_cache
from django.contrib import messages
from .models import CustomUser, Student, TempUser
from django.core.mail import send_mail
from django.conf import settings


@login_required(login_url='login')
@never_cache
def home(request):
    students = Student.objects.filter(user=request.user)
    return render(request, "accounts/home.html", {'user': request.user, 'students': students})


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]

        if CustomUser.objects.filter(username=username).exists():
            return render(request, "accounts/register.html", {"error": "Username is already present"})

        if CustomUser.objects.filter(email=email).exists():
            return render(request, "accounts/register.html", {"error": "Email is already present"})

        otp = str(random.randint(100000, 999999))
        TempUser.objects.update_or_create(email=email,
                                          defaults={'username': username, 'password': make_password(password),
                                                    'otp': otp})

        send_mail(subject='Your OTP Code', message=f'Your Otp for registration is: {otp}',
                  from_email=settings.EMAIL_HOST_USER, recipient_list=[email])
        request.session['email'] = email
        return redirect('verify-otp')

        # user = CustomUser.objects.create_user(username=username, email=email, password=password)
        # user.save()
        # return redirect('login')

    return render(request, "accounts/register.html")


def custom_login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, "accounts/login.html", {"error": "Invalid username and password"})

    return render(request, "accounts/login.html")


def custom_logout(request):
    logout(request)
    return redirect('login')


def submit_register(request):
    if request.method == "POST":
        full_name = request.POST.get("fullname")
        email = request.POST.get("email")
        dob = request.POST.get("dob")
        gender = request.POST.get("gender")
        course = request.POST.get("course")
        mobile = request.POST.get("mob")
        address = request.POST.get("add")
        image = request.FILES.get("image")

        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('/')
        elif Student.objects.filter(mobile=mobile).exists():
            messages.error(request, "Mobile number already exists")
            return redirect('/')

        Student.objects.create(
            user=request.user,
            full_name=full_name,
            email=email,
            dob=dob,
            gender=gender,
            course=course,
            mobile=mobile,
            address=address,
            image=image

        )
        subject = "Student Registeration Successful"
        message = f"Hi, {full_name} \n\n Your registration for the course {course} has been successfully done."
        recipient_list = [email]
        send_mail(subject, message, settings.EMAIL_HOST_USER, recipient_list)

        messages.success(request, f"{full_name} registered successfully")
        return redirect('submit_register')

    return render(request, "accounts/register.html")


def deleteUser(request, id):
    student = Student.objects.get(id=id, user=request.user)
    student.delete()
    messages.success(request, "User deleted successfully.")
    return redirect('home')


def editUser(request, id):
    student = Student.objects.get(id=id, user=request.user)
    if request.method == "POST":
        student.full_name = request.POST.get("fullname")
        student.email = request.POST.get("email")
        student.dob = request.POST.get("dob")
        student.gender = request.POST.get("gender")
        student.course = request.POST.get("course")
        student.mobile = request.POST.get("mob")
        student.address = request.POST.get("add")

        if request.FILES.get('image'):
            student.image = request.FILES.get('image')
        student.save()
        messages.success(request, "Student record uploaded successfully")
        return redirect('home')
    return render(request, "accounts/edit_student.html", {"student": student})


def verifyotp(request):
    email = request.session.get('email')
    if not email:
        messages.error(request, "session expired, Please register again")
        return redirect('register')

    try:
        temp_user = TempUser.objects.get(email=email)
    except TempUser.DoesNotExist:
        messages.error(request, "User not found")
        return redirect('register')


    if temp_user.is_otp_expired():
        temp_user.delete()
        messages.error(request, "OTP expired. Please register again")
        return redirect('register')

    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        if temp_user.otp == entered_otp:
            CustomUser.objects.create(username=temp_user.username, email=temp_user.email, password=temp_user.password)
            temp_user.delete()
            messages.success(
                request, "Registration complete. You can login now"
            )
            return redirect('login')
        else:
            messages.error(request, "Invalid OTP")


    return render(request, "accounts/verify-otp.html")


def contactus(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        full_message = f"From: {name}\nEmail: {email}\n\nMessage:\n{message}"

        try:
            send_mail(
                subject=subject,
                message=full_message,
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
            messages.success(request, "Your message has been sent successfully!")
        except Exception as e:
            messages.error(request, f"Something went wrong: {str(e)}")

        return redirect('home')

    return render(request, "accounts/contact.html")


def resendotp(request):
    email = request.session.get('email')

    if not email:
        messages.error(request, "session expired, Please register again")
        return redirect('register')

    try:
        temp_user = TempUser.objects.get(email=email)
        new_otp = str(random.randint(100000,999999))
        temp_user.otp = new_otp
        temp_user.created_at = timezone.now()
        temp_user.save()

        send_mail(subject="Your new OTP code", message=f"Your new OTP is:{new_otp}", from_email=settings.EMAIL_HOST_USER, recipient_list=[email])
        messages.success(request, "A new OTP has been sent to your mail")
        return redirect("verify-otp")

    except TempUser.DoesNotExist:
        messages.error(request, "User not found")
        return redirect('register')

