from calendar import error

from django.shortcuts import render, redirect
from .models import Student

def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')
        course = request.POST.get('course')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        dob = request.POST.get('dob')
        gender = request.POST.get('gender')
        address = request.POST.get('address')

        if name and roll_no and course:
            Student.objects.create(
                name=name,
                roll_no=roll_no,
                course=course,
                email=email,
                phone=phone,
                dob=dob,
                gender=gender,
                address=address
            )
            return render(request, 'myapp/register.html', {'show_success': True})
        else:
            return render(request, 'myapp/register.html', {'error': 'All fields are required'})

    return render(request, 'myapp/register.html')
