from django.http import HttpResponse
from django.shortcuts import render
from .serializers import Studentserializer
from .models import Student
from rest_framework.renderers import JSONRenderer
# Create your views here.

def show_data(request):
    stud = Student.objects.get(id=1)
    serializer = Studentserializer(stud)
    json_data = JSONRenderer().render(serializer.data)
    return HttpResponse(json_data, content_type="application/json")