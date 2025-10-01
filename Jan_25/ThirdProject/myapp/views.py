from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def Home(request):
    return render(request,"myapp/home.html")

def AboutPage(request):
    return render(request,"myapp/about.html")

def ServicePage(request):
    return render(request,"myapp/services.html")

def ContactPage(request):
    return render(request,"myapp/contact.html")


